"""The prompt assistant: tidying what a model answers, and the route around it.

No network: the httpx client is replaced by a double that records the request and
returns a canned completion, the same way `FakeComfy` stands in for ComfyUI.
"""
from __future__ import annotations

import base64
import copy

import httpx
import pytest
from fastapi import HTTPException

import db
import enhance
import main

ANGLES = ["front view", "front-left quarter view", "left side view", "back view",
          "eye-level shot", "low-angle shot", "close-up", "medium shot", "full shot"]

PNG = "data:image/png;base64," + base64.b64encode(b"\x89PNG fake").decode()


class _Resp:
    def __init__(self, status: int, payload, text: str = ""):
        self.status_code = status
        self._payload = payload
        self.text = text

    def json(self):
        if self._payload is None:
            raise ValueError("not json")
        return self._payload


@pytest.fixture
def llm(monkeypatch):
    """Swap the LLM client for a double. Returns the dict it records into."""
    seen: dict = {}

    def _install(content: str = "a line", *, status: int = 200, payload=..., error=None,
                 rejects_reasoning: bool = False):
        seen["bodies"] = []

        class Client:
            def __init__(self, **kwargs):
                seen["timeout"] = kwargs.get("timeout")
                seen["client_kwargs"] = kwargs

            async def __aenter__(self):
                return self

            async def __aexit__(self, *exc):
                return False

            async def post(self, url, json=None, headers=None):
                seen.update(url=url, body=json, headers=headers)
                seen["bodies"].append(json)
                if error:
                    raise error
                if rejects_reasoning and "reasoning_effort" in json:
                    return _Resp(400, {}, text="Unrecognized request argument: reasoning_effort")
                body = {"choices": [{"message": {"content": content}}]} if payload is ... else payload
                return _Resp(status, body, text=content if isinstance(content, str) else "")

        monkeypatch.setattr(enhance.httpx, "AsyncClient", Client)
        return seen

    return _install


@pytest.fixture
def configured(client):
    """Point the app at an LLM endpoint, through the real config route."""
    client.patch("/api/config", json={"comfy_url": "http://127.0.0.1:8188",
                                      "llm_url": "http://127.0.0.1:11434/v1",
                                      "llm_model": "small",
                                      "llm_vision_model": "small-vl"})
    yield client
    client.patch("/api/config", json={"comfy_url": "http://127.0.0.1:8188"})


# ---------------------------------------------------------------- the gate

def test_unconfigured_says_which_setting(client):
    client.patch("/api/config", json={"comfy_url": "http://127.0.0.1:8188"})
    assert client.get("/api/config").json()["llm_ok"] is False
    r = client.post("/api/enhance", json={"instruction": "write a take"})
    assert r.status_code == 400
    assert "Setup" in r.json()["detail"]


def test_config_keeps_the_llm_keys(client):
    """`save_config` writes model_dump() over the file: a key missing from the
    schema is a key deleted on the next save."""
    client.patch("/api/config", json={"comfy_url": "http://127.0.0.1:8188",
                                      "llm_url": "http://x/v1", "llm_model": "m",
                                      "llm_key": "secret"})
    out = client.get("/api/config").json()
    assert (out["llm_url"], out["llm_model"], out["llm_key"]) == ("http://x/v1", "m", "secret")
    assert out["llm_ok"] is True


# ---------------------------------------------------------------- cleaning

def test_strips_fences_numbering_quotes_and_preamble():
    answer = ('Here are four takes:\n'
              '```text\n'
              '1. "full body, walking, mid-stride"\n'
              '```\n')
    assert enhance.clean(answer, 1) == [{"label": "", "prompt": "full body, walking, mid-stride"}]


def test_splits_label_from_prompt_on_the_first_bar():
    lines = enhance.clean("walking | full body, mid-stride | still", 1)
    assert lines == [{"label": "walking", "prompt": "full body, mid-stride | still"}]


def test_a_line_without_a_bar_is_all_prompt():
    assert enhance.clean("close-up, eyes to camera", 1)[0]["label"] == ""


def test_n_truncates_but_fewer_is_accepted():
    six = "\n".join(f"l{i} | p{i}" for i in range(6))
    assert len(enhance.clean(six, 4)) == 4
    assert len(enhance.clean("a\nb\nc", 4)) == 3


def test_a_reasoning_model_keeps_its_reasoning_to_itself():
    answer = "<think>\nMaybe walking?\nOr sitting.\n</think>\nfull body, walking"
    assert enhance.clean(answer, 4) == [{"label": "", "prompt": "full body, walking"}]


def test_the_same_line_twice_is_one_line():
    """Four identical takes are one take with four variations, which the count
    box already does."""
    assert len(enhance.clean("walking\nWALKING\nsitting", 4)) == 2


def test_clamp_keeps_the_vocabulary_and_drops_the_rest():
    out = enhance.clean("right side view, eye-level shot, dramatic lighting, 8k",
                        1, ANGLES + ["right side view"])
    assert out[0]["prompt"] == "eye-level shot right side view"


def test_clamp_prefers_the_longer_phrase():
    """`front view` is not what `front-left quarter view` means."""
    out = enhance.clean("front-left quarter view close-up", 1, ANGLES)
    assert out[0]["prompt"] == "front-left quarter view close-up"


def test_clamp_drops_a_line_with_nothing_from_the_vocabulary():
    assert enhance.clean("dramatic lighting", 1, ANGLES) == []


# ---------------------------------------------------------------- the request

def test_context_and_vocabulary_reach_the_model(configured, llm):
    seen = llm("from behind | back view, close-up, dramatic lighting")
    r = configured.post("/api/enhance", json={
        "instruction": "write a take", "context": "white dress, on a beach",
        "n": 2, "allowed": ANGLES})
    assert r.status_code == 200
    assert r.json()["lines"] == [{"label": "from behind", "prompt": "back view close-up"}]
    sent = seen["body"]["messages"][-1]["content"]
    assert "white dress, on a beach" in sent
    assert "Do not repeat" in sent and "contradicts" in sent
    assert "back view" in sent
    assert seen["url"].endswith("/chat/completions")
    assert seen["body"]["model"] == "small"


def test_an_endpoint_url_that_is_already_complete_is_left_alone(client, llm):
    client.patch("/api/config", json={"comfy_url": "http://127.0.0.1:8188",
                                      "llm_url": "http://x/v1/chat/completions",
                                      "llm_model": "m"})
    seen = llm("a")
    client.post("/api/enhance", json={"instruction": "write"})
    assert seen["url"] == "http://x/v1/chat/completions"


def test_thinking_is_asked_for_and_dropped_if_refused(configured, llm):
    """A reasoning model spends ten times the tokens thinking about four short
    lines as writing them. An endpoint that does not know the parameter gets the
    same request again without it, rather than an error."""
    seen = llm("a line", rejects_reasoning=True)
    r = configured.post("/api/enhance", json={"instruction": "x"})
    assert r.status_code == 200
    assert [("reasoning_effort" in b) for b in seen["bodies"]] == [True, False]


def test_a_key_is_sent_as_a_bearer_token(client, llm):
    client.patch("/api/config", json={"comfy_url": "http://127.0.0.1:8188",
                                      "llm_url": "http://x/v1", "llm_model": "m",
                                      "llm_key": "abc"})
    seen = llm("a")
    client.post("/api/enhance", json={"instruction": "write"})
    assert seen["headers"]["Authorization"] == "Bearer abc"


# ---------------------------------------------------------------- images

def test_a_picked_photo_travels_with_the_vision_model(configured, llm):
    seen = llm("a black dress, thin straps")
    r = configured.post("/api/enhance", json={"instruction": "read the wardrobe", "image": PNG})
    assert r.status_code == 200
    parts = seen["body"]["messages"][-1]["content"]
    assert parts[-1]["image_url"]["url"] == PNG
    assert seen["body"]["model"] == "small-vl"


def test_the_explicit_text_model_can_also_be_the_vision_model(configured, llm):
    configured.patch("/api/config", json={"comfy_url": "http://127.0.0.1:8188",
                                           "llm_url": "http://127.0.0.1:11434/v1",
                                           "llm_model": "same-vision-model",
                                           "llm_vision_model": "same-vision-model"})
    seen = llm("a black dress")

    response = configured.post("/api/enhance", json={"instruction": "read the wardrobe", "image": PNG})

    assert response.status_code == 200
    assert seen["body"]["model"] == "same-vision-model"


def test_an_image_without_explicit_vision_is_refused_before_provider_call(configured, llm):
    configured.patch("/api/config", json={"comfy_url": "http://127.0.0.1:8188",
                                           "llm_url": "http://127.0.0.1:11434/v1",
                                           "llm_model": "small"})
    seen = llm("must not be called")

    response = configured.post("/api/enhance", json={"instruction": "read the wardrobe", "image": PNG})

    assert response.status_code == 409
    assert response.json()["detail"]["code"] == "vision_unavailable"
    assert "Setup" in response.json()["detail"]["message"]
    assert "manually" in response.json()["detail"]["message"]
    assert "body" not in seen


def test_image_provider_refusal_is_secret_safe_and_saves_no_look(configured, llm):
    configured.patch("/api/config", json={
        "comfy_url": "http://127.0.0.1:8188",
        "llm_url": "https://assistant.invalid/path/v1?token=sentinel-query",
        "llm_model": "text-model",
        "llm_vision_model": "vision-model",
        "llm_key": "sentinel-key-secret",
    })
    existing = db.q("SELECT * FROM saved_look_version ORDER BY look_key, version")
    llm('provider body sentinel-provider-secret', status=403)

    response = configured.post("/api/enhance", json={"instruction": "read this image", "image": PNG})

    assert response.status_code == 502
    detail = response.json()["detail"]
    assert detail["code"] == "vision_request_failed"
    assert "Setup" in detail["message"] and "manually" in detail["message"]
    assert all(secret not in str(detail) for secret in (
        "assistant.invalid", "/path/v1", "sentinel-query", "sentinel-key-secret",
        "sentinel-provider-secret", PNG,
    ))
    assert db.q("SELECT * FROM saved_look_version ORDER BY look_key, version") == existing


@pytest.mark.anyio
@pytest.mark.parametrize("config", [
    {},
    {"llm_url": " ", "llm_model": "text", "llm_vision_model": "vision"},
    {"llm_url": "http://assistant/v1", "llm_model": "\t", "llm_vision_model": "vision"},
    {"llm_url": ["http://assistant/v1"], "llm_model": "text", "llm_vision_model": "vision"},
    {"llm_url": "http://assistant/v1", "llm_model": {"id": "text"}, "llm_vision_model": "vision"},
    {"llm_url": "http://assistant/v1", "llm_model": "text"},
    {"llm_url": "http://assistant/v1", "llm_model": "text", "llm_vision_model": "  "},
    {"llm_url": "http://assistant/v1", "llm_model": "text", "llm_vision_model": 7},
])
async def test_invalid_visual_configuration_never_opens_http(config, monkeypatch):
    def unexpected_http(*args, **kwargs):
        pytest.fail("an image request crossed the HTTP boundary without vision capability")

    monkeypatch.setattr(enhance.httpx, "AsyncClient", unexpected_http)
    with pytest.raises(HTTPException) as exc:
        await enhance.run(config, enhance.EnhanceIn(instruction="read the image", image=PNG))

    assert exc.value.status_code == 409
    assert exc.value.detail["code"] == "vision_unavailable"


def test_the_size_of_what_goes_out_is_logged_without_the_image_in_it(configured, llm, caplog):
    """A round of eight photographs carries the writer's instruction, the manner
    block, the register and the chunk note, and a round that runs slow reads as a
    slow model until something says how big the request got. The image is the one
    thing deliberately left out of the number: a data URI is megabytes of base64
    and it would drown the figure the log exists for."""
    llm("a black dress, thin straps")
    with caplog.at_level("INFO", logger="idevgen.enhance"):
        r = configured.post("/api/enhance",
                            json={"instruction": "read the wardrobe" + "!" * 900,
                                  "image": PNG})
    assert r.status_code == 200
    said = [m for m in caplog.messages if m.startswith("asking ")]
    assert len(said) == 1, caplog.messages
    # The instruction and not the picture: 917 characters of it, and the PNG runs
    # to more than that on its own.
    assert " 917 of instruction" in said[0], said[0]


def test_a_body_that_is_not_an_image_is_refused(configured, llm):
    llm("a")
    r = configured.post("/api/enhance", json={"instruction": "x", "image": "data:text/html,<b>"})
    assert r.status_code == 400


def test_an_oversized_image_is_refused(configured, llm):
    llm("a")
    big = "data:image/png;base64," + "A" * (enhance.MAX_IMAGE_BYTES // 3 * 4 + 8)
    r = configured.post("/api/enhance", json={"instruction": "x", "image": big})
    assert r.status_code == 413


def test_a_shot_with_no_photo_is_one_readable_line(configured, llm, seeded):
    llm("a")
    sid = configured.post("/api/sessions", json={
        "model_id": seeded["model_id"], "name": "s",
        "shots": [{"prompt": "walking"}]}).json()["id"]
    shot_id = configured.get(f"/api/sessions/{sid}").json()["shots"][0]["id"]
    r = configured.post("/api/enhance", json={"instruction": "x", "shot_id": shot_id})
    assert r.status_code == 400
    assert "\n" not in r.json()["detail"]


def test_a_shot_photo_wins_over_a_body_image(configured, llm, seeded):
    """A photo the app owns is one we can name; the body is whatever the browser
    read off the disk."""
    seen = llm("a")
    sid = configured.post("/api/sessions", json={
        "model_id": seeded["model_id"], "name": "s", "shots": []}).json()["id"]
    shot = configured.post(f"/api/sessions/{sid}/import", content=b"\x89PNG\r\n\x1a\n data").json()
    configured.post("/api/enhance", json={"instruction": "x", "shot_id": shot["id"], "image": PNG})
    sent = seen["body"]["messages"][-1]["content"][-1]["image_url"]["url"]
    assert sent.startswith("data:image/png;base64,") and sent != PNG


# ---------------------------------------------------------------- discovery

TAGS = {"models": [
    {"name": "qwen3.5:9b", "details": {"families": ["qwen35"], "parameter_size": "9.0B"}},
    {"name": "llava:latest", "details": {"families": ["llama", "clip"], "parameter_size": "7B"}},
    {"name": "qwen2.5vl:7b", "details": {"families": ["qwen25vl"], "parameter_size": "8.3B"}},
    {"name": "llama3.2-vision:11b", "details": {"families": ["mllama"], "parameter_size": "10.7B"}},
]}


@pytest.fixture
def endpoints(monkeypatch):
    """Fake hosts answering `/v1/models` and, for an Ollama, `/api/tags` and
    `/api/show`. `caps` is {model: [capability]}; a model missing from it is one
    whose manifest predates the field, so the families decide instead."""
    def _install(answering: dict, tags: dict | None = TAGS, caps: dict | None = None,
                 listing_status: int = 200):
        asked: list[str] = []
        sent_headers: dict = {}

        class Client:
            def __init__(self, **kwargs):
                sent_headers.update(kwargs.get("headers") or {})

            async def __aenter__(self):
                return self

            async def __aexit__(self, *exc):
                return False

            async def post(self, url, json=None, headers=None):
                asked.append(url)
                if not url.endswith("/api/show"):
                    raise httpx.ConnectError("no such route")
                return _Resp(200, {"capabilities": (caps or {}).get(json["model"])})

            async def get(self, url):
                asked.append(url)
                if url.endswith("/api/tags"):
                    # `tags=None` is an endpoint that is not Ollama: no such route.
                    if tags is None:
                        raise httpx.ConnectError("no such route")
                    return _Resp(200, tags)
                base = url[: -len("/models")]
                if base not in answering:
                    raise httpx.ConnectError("connection refused")
                if listing_status >= 400:
                    return _Resp(listing_status, {})
                return _Resp(200, {"data": [{"id": i} for i in answering[base]]})

        monkeypatch.setattr(enhance.httpx, "AsyncClient", Client)
        return {"asked": asked, "headers": sent_headers}

    return _install


def test_probing_finds_the_first_endpoint_that_answers(client, endpoints):
    endpoints({enhance.PROBE_URLS[1]: ["a-model"]})
    out = client.post("/api/llm/models", json={}).json()
    assert out["url"] == enhance.PROBE_URLS[1]
    assert out["models"] == [{"id": "a-model", "vision": False, "params": 0.0}]


def test_the_list_arrives_biggest_first(client, endpoints):
    """The one worth offering by default, not the one that sorts first by name."""
    endpoints({"http://x/v1": [m["name"] for m in TAGS["models"]]})
    out = client.post("/api/llm/models", json={"url": "http://x/v1"}).json()
    assert [m["id"] for m in out["models"]][:2] == ["llama3.2-vision:11b", "qwen3.5:9b"]


def test_what_ollama_reports_wins_over_the_families(client, endpoints):
    """A current model can read photos with nothing in its families saying so —
    Qwen3.5 is natively multimodal and calls itself `qwen35`. Only
    `/api/show` knows, so only `/api/show` decides when it answers."""
    tags = {"models": [
        {"name": "new:9b", "details": {"families": ["qwen35"], "parameter_size": "9B"}},
        {"name": "old:9b", "details": {"families": ["llama"], "parameter_size": "9B"}},
    ]}
    endpoints({"http://x/v1": ["new:9b", "old:9b"]}, tags=tags,
              caps={"new:9b": ["completion", "vision"], "old:9b": ["completion"]})
    models = client.post("/api/llm/models", json={"url": "http://x/v1"}).json()["models"]
    assert {m["id"]: m["vision"] for m in models} == {"new:9b": True, "old:9b": False}


def test_a_bolted_on_clip_tower_sorts_under_the_rest(client, endpoints):
    """Bigger, older and worse at reading a garment: offered, but not first."""
    tags = {"models": [
        {"name": "llava:13b", "details": {"families": ["llama", "clip"], "parameter_size": "13B"}},
        {"name": "native:8b", "details": {"families": ["qwen3vl"], "parameter_size": "8B"}},
    ]}
    endpoints({"http://x/v1": ["llava:13b", "native:8b"]}, tags=tags)
    models = client.post("/api/llm/models", json={"url": "http://x/v1"}).json()["models"]
    assert [m["id"] for m in models] == ["native:8b", "llava:13b"]


def test_vision_is_read_from_the_families_not_the_name(client, endpoints):
    """Names that say nothing: `clip` and `mllama` are vision towers, a family
    ending in `vl` is a Qwen-VL, and a plain text family is not."""
    tags = {"models": [
        {"name": "one:8b", "details": {"families": ["llama", "clip"], "parameter_size": "8B"}},
        {"name": "two:8b", "details": {"families": ["mllama"], "parameter_size": "8B"}},
        {"name": "three:8b", "details": {"families": ["qwen25vl"], "parameter_size": "8B"}},
        {"name": "four:8b", "details": {"families": ["qwen35"], "parameter_size": "8B"}},
    ]}
    endpoints({"http://x/v1": [m["name"] for m in tags["models"]]}, tags=tags)
    models = client.post("/api/llm/models", json={"url": "http://x/v1"}).json()["models"]
    assert {m["id"]: m["vision"] for m in models} == {
        "one:8b": True, "two:8b": True, "three:8b": True, "four:8b": False}


def test_an_endpoint_that_says_nothing_claims_nothing(client, endpoints):
    """A hosted endpoint has no `/api/tags` to ask, and guessing from the name is
    a list of fragments that goes stale. Nothing is claimed, and the screen then
    offers every model for the photo job instead of a lucky few."""
    endpoints({"http://x/v1": ["plain-8b", "some-vl-7b"]}, tags=None)
    models = client.post("/api/llm/models", json={"url": "http://x/v1"}).json()["models"]
    assert [m["vision"] for m in models] == [False, False]


def test_a_full_completions_url_is_accepted(client, endpoints):
    endpoints({"http://x/v1": ["m"]})
    out = client.post("/api/llm/models", json={"url": "http://x/v1/chat/completions"}).json()
    assert out["url"] == "http://x/v1"


def test_an_endpoint_that_lists_nothing_is_still_an_endpoint(client, endpoints):
    """A hosted API that only serves chat — or one whose listing needs a key it
    was not given — is perfectly usable: the model name is typed in. Refusing it
    would be the app calling a working endpoint broken."""
    endpoints({"http://api/v1": []}, tags=None, listing_status=401)
    out = client.post("/api/llm/models", json={"url": "http://api/v1"})
    assert out.status_code == 200
    assert out.json() == {"url": "http://api/v1", "models": []}


def test_a_url_nothing_answers_at_is_still_an_error(client, endpoints):
    endpoints({}, tags=None)
    r = client.post("/api/llm/models", json={"url": "http://typo/v1"})
    assert r.status_code == 404
    assert "http://typo/v1" in r.json()["detail"]


def test_the_key_is_sent_when_listing(client, endpoints):
    """A hosted endpoint lists nothing without it."""
    seen = endpoints({"http://api/v1": ["m"]}, tags=None)
    client.post("/api/llm/models", json={"url": "http://api/v1", "key": "secret"})
    assert seen["headers"]["Authorization"] == "Bearer secret"


def test_a_pasted_completions_url_is_reduced_to_its_base(client, endpoints):
    """Providers spell that last part differently — MiniMax's own older path is
    `/text/chatcompletion_v2`."""
    seen = endpoints({"http://api/v1": ["m"]}, tags=None)
    out = client.post("/api/llm/models",
                      json={"url": "http://api/v1/text/chatcompletion_v2"}).json()
    assert out["url"] == "http://api/v1"
    assert "http://api/v1/models" in seen["asked"]


def test_nothing_listening_names_the_ports_it_tried(client, endpoints):
    endpoints({})
    r = client.post("/api/llm/models", json={})
    assert r.status_code == 404
    assert "11434" in r.json()["detail"]


# ---------------------------------------------------------------- draft test

def test_llm_test_uses_only_the_submitted_draft_and_preserves_config(client, llm):
    client.patch("/api/config", json={
        "comfy_url": "http://127.0.0.1:8188",
        "llm_url": "http://persisted.invalid/v1",
        "llm_model": "persisted-model",
        "llm_key": "persisted-key",
    })
    config_before = copy.deepcopy(main.CONFIG)
    file_before = main.CONFIG_PATH.read_bytes()
    seen = llm("A red mug beside draft key.")

    response = client.post("/api/llm/test", json={
        "url": "https://api.minimax.io/v1",
        "model": "MiniMax-M3.1-Flash-Preview",
        "key": "draft key",
    })

    assert response.status_code == 200
    assert response.json() == {"reply": "A red mug beside [REDACTED]."}
    assert isinstance(response.json()["reply"], str)
    assert len(response.json()["reply"]) <= 240
    assert "\n" not in response.json()["reply"]
    assert seen["url"] == "https://api.minimax.io/v1/chat/completions"
    assert seen["body"]["model"] == "MiniMax-M3.1-Flash-Preview"
    assert seen["headers"]["Authorization"] == "Bearer draft key"
    assert seen["body"]["reasoning_split"] is True
    assert seen["body"]["reasoning_effort"] == "low"
    assert "image_url" not in str(seen["body"]["messages"])
    assert main.CONFIG == config_before
    assert main.CONFIG_PATH.read_bytes() == file_before


def test_llm_test_minimax_flash_uses_low_without_compatibility_retry(client, monkeypatch):
    requests = []

    class Client:
        def __init__(self, **_kwargs):
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, *_exc):
            return False

        async def post(self, _url, json=None, headers=None):
            requests.append(json)
            if json.get("reasoning_effort") == "none":
                return _Resp(400, {}, text="reasoning_effort none is unsupported")
            return _Resp(200, {"choices": [{"message": {"content": "A red mug sits on a table."}}]})

    monkeypatch.setattr(enhance.httpx, "AsyncClient", Client)
    response = client.post("/api/llm/test", json={
        "url": "https://api.minimax.io/v1",
        "model": "MiniMax-M3.1-Flash",
    })

    assert response.status_code == 200
    assert len(requests) == 1
    assert requests[0]["model"] == "MiniMax-M3.1-Flash"
    assert requests[0]["reasoning_effort"] == "low"
    assert requests[0]["reasoning_split"] is True


@pytest.mark.parametrize("key_field", [{}, {"key": ""}], ids=["omitted", "empty"])
def test_llm_test_allows_local_models_without_a_key(client, llm, key_field):
    seen = llm("A red mug sits on a table. " + "x" * 300)
    response = client.post("/api/llm/test", json={
        "url": "http://127.0.0.1:11434/v1",
        "model": "qwen3.5:9b",
        **key_field,
    })

    assert response.status_code == 200
    assert len(response.json()["reply"]) == 240
    assert "Authorization" not in seen["headers"]


@pytest.mark.parametrize("content", [
    "",
    "<think>private reasoning</think>",
    "<think>truncated private reasoning",
])
def test_llm_test_rejects_empty_or_reasoning_only_content(client, llm, content):
    llm(content)
    response = client.post("/api/llm/test", json={
        "url": "http://assistant.invalid/v1", "model": "small",
    })

    assert response.status_code == 502
    assert "no usable text" in response.json()["detail"]
    assert "private reasoning" not in str(response.json())


def test_llm_test_rejects_reasoning_without_text_content(client, llm):
    llm(payload={"choices": [{"message": {"content": None, "reasoning": "private reasoning"}}]})
    response = client.post("/api/llm/test", json={
        "url": "http://assistant.invalid/v1", "model": "small",
    })

    assert response.status_code == 502
    assert "private reasoning" not in str(response.json())


def test_llm_test_provider_failure_hides_key_and_upstream_body(client, llm):
    llm("upstream body private-provider-text", status=503)
    response = client.post("/api/llm/test", json={
        "url": "https://assistant.invalid/v1", "model": "small", "key": "draft-secret",
    })

    assert response.status_code == 502
    detail = response.json()["detail"]
    assert "503" in detail and "assistant.invalid/v1" in detail
    assert "draft-secret" not in detail and "private-provider-text" not in detail


def test_llm_test_transport_failure_hides_exception_text(client, llm):
    llm(error=httpx.ConnectError("transport leaked draft-secret"))
    response = client.post("/api/llm/test", json={
        "url": "https://assistant.invalid/v1", "model": "small", "key": "draft-secret",
    })

    assert response.status_code == 502
    assert "ConnectError" in response.json()["detail"]
    assert "draft-secret" not in str(response.json())
    assert "transport leaked" not in str(response.json())


@pytest.mark.parametrize("payload", [
    {},
    {"url": "", "model": "small"},
    {"url": "file:///tmp/assistant", "model": "small"},
    {"url": "http://assistant.invalid/v1?token=x", "model": "small"},
    {"url": "http://assistant.invalid/v1#fragment", "model": "small"},
    {"url": "http://fixture-user:fixture-password@localhost/v1", "model": "small"},
    {"url": "http://assistant.invalid:70000/v1", "model": "small"},
    {"url": "http://[broken/v1", "model": "small"},
    {"url": 7, "model": "small"},
    {"url": "http://assistant.invalid/v1", "model": None},
    {"url": "http://assistant.invalid/v1", "model": " \n "},
    {"url": "http://assistant.invalid/v1", "model": "bad\nmodel"},
    {"url": "http://assistant.invalid/v1", "model": "small", "key": 7},
    {"url": "http://assistant.invalid/v1", "model": "small", "key": "bad\r\nheader"},
    {"url": "http://assistant.invalid/v1", "model": "small", "key": "non-ascii-ñ"},
], ids=[
    "missing-fields", "blank-url", "unsupported-scheme", "query", "fragment",
    "url-credentials", "invalid-port", "malformed-ipv6", "non-string-url",
    "non-string-model", "blank-model", "control-model", "non-string-key",
    "header-control-key", "non-ascii-key",
])
def test_llm_test_rejects_invalid_draft_before_http(client, monkeypatch, payload):
    def unexpected_http(*_args, **_kwargs):
        pytest.fail("an invalid draft reached the HTTP boundary")

    monkeypatch.setattr(enhance.httpx, "AsyncClient", unexpected_http)
    response = client.post("/api/llm/test", json=payload)

    assert response.status_code == 422


# ---------------------------------------------------------------- failures

def test_an_endpoint_that_is_down_names_the_url(configured, llm):
    llm(error=httpx.ConnectError("connection refused"))
    r = configured.post("/api/enhance", json={"instruction": "x"})
    assert r.status_code == 502
    assert "127.0.0.1:11434" in r.json()["detail"]
    assert "Traceback" not in r.json()["detail"]


def test_a_timeout_still_says_something(configured, llm):
    """`str(ReadTimeout())` is the empty string, and "did not answer: " with
    nothing after it is the least useful line this app could print."""
    llm(error=httpx.ReadTimeout(""))
    detail = configured.post("/api/enhance", json={"instruction": "x"}).json()["detail"]
    assert "ReadTimeout" in detail and str(enhance.TIMEOUT) in detail


def test_a_non_200_is_one_sentence(configured, llm):
    llm("model not found", status=404)
    r = configured.post("/api/enhance", json={"instruction": "x"})
    assert r.status_code == 502
    assert "404" in r.json()["detail"]


def test_an_answer_that_is_not_a_completion_is_refused(configured, llm):
    llm(payload={"unexpected": True})
    r = configured.post("/api/enhance", json={"instruction": "x"})
    assert r.status_code == 502


def test_the_explicit_register_rides_on_the_system_message():
    """A standing rule about how to write belongs in SYSTEM, not in paragraph
    thirty of the caller's brief — which is where it was while the writer went on
    hedging the act into a pose."""
    plain = enhance._messages(enhance.EnhanceIn(instruction="write a line"), "")
    assert enhance.EXPLICIT_SYSTEM not in plain[0]["content"]

    explicit = enhance._messages(
        enhance.EnhanceIn(instruction="write a line", register="explicit"), "")
    assert explicit[0]["role"] == "system"
    assert enhance.EXPLICIT_SYSTEM in explicit[0]["content"]
    # And it does not leak into what the caller asked for.
    assert "penetrating her" not in explicit[1]["content"]


def test_the_register_says_which_of_the_two_bodies_is_introduced():
    """The same lesson twice. Written out in the caller's brief, with its
    measurement attached, it was ignored: nineteen lines of twenty opened `a naked
    man and a naked woman`, and the one the repair could not fix came back as a
    photograph of two women. Moved here, 0 of 20 did it."""
    assert "a naked woman" in enhance.EXPLICIT_SYSTEM
    assert "a naked man" in enhance.EXPLICIT_SYSTEM


def test_fields_come_back_as_headed_blocks():
    """The writer answers in fields; the join is where they become a prompt.

    Headed blocks and not one paragraph, because the paragraph is what made the
    photographs look like a paid shoot: measured 2026-08-21, three photographs
    shot on one seed each came back as a lit set written as ~300 words of prose
    and as a phone snapshot written as blocks, which is also the shape the
    workflow's own default prompt is written in. An empty field brings no
    heading with it.
    """
    answer = ('```json\n{"photographs": [{"camera": "Taken from her left side, a waist-up '
              'photograph", "act": "a naked man behind her, his penis inside her.", '
              '"him": "his bare chest above her back", "face": ""}]}\n```')
    assert enhance.clean_fields(answer, ["camera", "act", "him", "face"], 4) == [
        {"label": "", "prompt": "Angle & Framing:\nTaken from her left side, a waist-up "
                                "photograph.\n\nPose:\na naked man behind her, his penis "
                                "inside her.\n\nSecond Subject:\nhis bare chest above her "
                                "back."}]


def test_a_field_set_that_is_not_the_shoot_still_joins_flat():
    """The headings belong to the six fields of a photograph. Anything else — a
    caller asking for two fields of its own — keeps the join it always had rather
    than growing headings nobody wrote."""
    answer = '{"photographs": [{"a": "one", "b": "two"}]}'
    assert enhance.clean_fields(answer, ["a", "b"], 1) == [
        {"label": "", "prompt": "one. two."}]


def test_an_answer_that_is_not_json_says_so():
    """`response_format` is a request, not a guarantee: every endpoint here is
    OpenAI-*compatible*, and a 502 that names the problem beats a line of prose
    queued as a prompt."""
    with pytest.raises(HTTPException) as exc:
        enhance.clean_fields("Here are your photographs:", ["camera"], 4)
    assert exc.value.status_code == 502


def test_a_truncated_answer_keeps_the_photographs_that_closed():
    """Measured, one answer in eighteen: the model runs out of room in the middle
    of the fourth photograph and the outer object never closes. Throwing all four
    away for the sake of the fourth turns a short round — which the caller simply
    asks again for — into a dead shoot."""
    answer = ('{"photographs": [{"camera": "Taken from her left side", "act": "she stands"}, '
              '{"camera": "Taken from behind her", "act": "she kneels"}, '
              '{"camera": "Taken from directly in front of her", "act": "she lea')
    out = enhance.clean_fields(answer, ["camera", "act"], 4)
    assert [r["prompt"] for r in out] == [
        "Angle & Framing:\nTaken from her left side.\n\nPose:\nshe stands.",
        "Angle & Framing:\nTaken from behind her.\n\nPose:\nshe kneels."]


def test_the_headings_name_the_fields_the_writer_is_asked_for():
    """`SHOOT_FIELDS` lives in the frontend and `BLOCK_HEADINGS` in the backend,
    and nothing joins them: a field added to one and not the other loses its
    heading and lands in the flat fallback, which is the format measured to come
    back as a lit set instead of a phone snapshot. `technique` was added to both
    by hand once already."""
    import pathlib
    import re

    src = (pathlib.Path(__file__).resolve().parents[1]
           / "frontend/src/kinds.js").read_text(encoding="utf-8")
    listed = re.search(r"SHOOT_FIELDS\s*=\s*\[(.*?)\]", src, re.S)
    assert listed, "SHOOT_FIELDS is no longer a literal array in kinds.js"
    fields = re.findall(r"'([^']+)'", listed.group(1))
    assert fields == list(enhance.BLOCK_HEADINGS), (fields, enhance.BLOCK_HEADINGS)


def test_the_json_skeleton_leaves_technique_out_on_purpose():
    """The skeleton in `SHOOT_LINE_INSTRUCTION` lists eleven of the twelve keys,
    and the missing one is `technique`. That is the switch, not an oversight: the
    writer copies the example over the rule, and `directed` — which defines the
    field in no block of its own — writes a director-of-photography lighting plan
    the moment the key appears. Measured 2026-08-21, n=25: 23 lines of 23, and a
    bullet of its own moved no render in a twelve-seed A/B. A future pass that
    tidies the example into line with `SHOOT_FIELDS` turns it back on."""
    import pathlib
    import re

    src = (pathlib.Path(__file__).resolve().parents[1]
           / "frontend/src/kinds.js").read_text(encoding="utf-8")
    skeleton = re.search(r"THE ELEVEN FIELDS\.(.*?)one object per photograph", src, re.S)
    assert skeleton, "the JSON skeleton is no longer introduced as THE ELEVEN FIELDS"
    keys = [k for k in re.findall(r'"(\w+)":', skeleton.group(1)) if k != "photographs"]
    assert keys == [f for f in enhance.BLOCK_HEADINGS if f != "technique"], keys


# ---------------------------------------------------------------- structured transport (Task 2.2)


@pytest.mark.anyio
@pytest.mark.parametrize("model,effort", [
    ("MiniMax-M3", "none"),
    ("MiniMax-M3.1-Flash-Preview", "low"),
])
async def test_minimax_separates_reasoning_before_strict_visual_json(llm, model, effort):
    config = {"llm_url": "https://api.minimax.io/v1", "llm_model": "writer",
              "llm_vision_model": model}
    seen = llm(payload={"choices": [{"message": {
        "content": '{"appearance":"short hair","garments":[],"unresolved":[]}',
        "reasoning_content": "Separate provider reasoning, never proposal data.",
    }}]})
    evidence = {}
    result = await enhance.run_structured(
        config, enhance.EnhanceIn(instruction="read image", image=PNG), request_evidence=evidence,
    )
    assert result == {"appearance": "short hair", "garments": [], "unresolved": []}
    assert len(seen["bodies"]) == 1
    assert seen["body"]["reasoning_split"] is True
    assert seen["body"]["reasoning_effort"] == effort
    assert evidence["parameters"]["reasoning_split"] is True
    assert evidence["parameters"]["reasoning_effort"] == effort


@pytest.mark.anyio
async def test_minimax_reasoning_options_do_not_leak_to_other_providers(llm):
    seen = llm('{"ok":true}')
    await enhance.run_structured(
        {"llm_url": "https://api.minimax.io.example/v1", "llm_model": "MiniMax-M3.1-Flash-Preview"},
        enhance.EnhanceIn(instruction="write JSON"),
    )
    assert "reasoning_split" not in seen["body"]
    assert seen["body"]["reasoning_effort"] == "none"

@pytest.mark.anyio
async def test_structured_returns_keys_in_provider_order(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    llm('{"zebra": 1, "apple": 2, "mango": 3}')
    res = await enhance.run_structured(config, enhance.EnhanceIn(instruction="ordered"))
    assert list(res.keys()) == ["zebra", "apple", "mango"]
    assert res == {"zebra": 1, "apple": 2, "mango": 3}


@pytest.mark.anyio
async def test_structured_preserves_nested_objects_and_arrays(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    llm('{"details": {"z": 10, "a": 20}, "items": [{"id": 2, "name": "second"}, {"id": 1, "name": "first"}]}')
    res = await enhance.run_structured(config, enhance.EnhanceIn(instruction="nested"))
    assert list(res["details"].keys()) == ["z", "a"]
    assert res["details"] == {"z": 10, "a": 20}
    assert res["items"] == [{"id": 2, "name": "second"}, {"id": 1, "name": "first"}]


@pytest.mark.anyio
async def test_structured_preserves_exact_values_and_types(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    payload = (
        '{"empty_str": "", "null_val": null, "bool_false": false, '
        '"num_zero": 0, "spaced_str": "  hello \\n world  ", '
        '"float_val": 12.34, "extra_field": "bonus"}'
    )
    llm(payload)
    res = await enhance.run_structured(config, enhance.EnhanceIn(instruction="exact"))
    assert res["empty_str"] == ""
    assert res["null_val"] is None
    assert res["bool_false"] is False
    assert res["num_zero"] == 0
    assert res["spaced_str"] == "  hello \n world  "
    assert res["float_val"] == 12.34
    assert res["extra_field"] == "bonus"


@pytest.mark.anyio
async def test_structured_does_not_flatten_or_truncate_or_clean(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    llm('{"takes": ["first take with other words", "second take with other words"]}')
    p = enhance.EnhanceIn(instruction="write takes", n=1, allowed=["only", "these"])
    res = await enhance.run_structured(config, p)
    assert res == {"takes": ["first take with other words", "second take with other words"]}


@pytest.mark.anyio
async def test_structured_sends_json_object_response_format_and_json_system_even_without_fields(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    seen = llm('{"ok": true}')
    p = enhance.EnhanceIn(instruction="generate plan")
    await enhance.run_structured(config, p)
    assert seen["body"]["response_format"] == {"type": "json_object"}
    system_content = seen["body"]["messages"][0]["content"]
    assert "Answer with one JSON object" in system_content
    assert "never copy words from it verbatim" not in system_content
    assert "Preserve source text, identifiers, values and types exactly when requested" in system_content


@pytest.mark.anyio
async def test_structured_preserves_caller_fields_order_in_body_instruction(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    fields = ["worn", "act", "camera"]
    seen = llm('{"worn": "dress", "act": "standing", "camera": "front"}')
    p = enhance.EnhanceIn(instruction="extract", fields=fields)
    await enhance.run_structured(config, p)
    assert p.fields == ["worn", "act", "camera"]
    assert seen["body"]["response_format"] == {"type": "json_object"}


@pytest.mark.anyio
async def test_structured_rejects_duplicate_top_level_keys(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    llm('{"item": 1, "item": 2}')
    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured(config, enhance.EnhanceIn(instruction="dup"))
    assert exc.value.status_code == 502
    assert "invalid structured JSON" in exc.value.detail


@pytest.mark.anyio
async def test_structured_rejects_duplicate_nested_keys(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    llm('{"outer": {"nested": 1, "nested": 2}}')
    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured(config, enhance.EnhanceIn(instruction="dup_nested"))
    assert exc.value.status_code == 502
    assert "invalid structured JSON" in exc.value.detail


@pytest.mark.anyio
async def test_structured_rejects_top_level_array(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    llm('[{"a": 1}, {"b": 2}]')
    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured(config, enhance.EnhanceIn(instruction="array"))
    assert exc.value.status_code == 502
    assert "not a JSON object" in exc.value.detail


@pytest.mark.anyio
async def test_structured_rejects_top_level_scalar_and_null(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    for scalar in ('"a string"', '123', 'true', 'null'):
        llm(scalar)
        with pytest.raises(HTTPException) as exc:
            await enhance.run_structured(config, enhance.EnhanceIn(instruction="scalar"))
        assert exc.value.status_code == 502
        assert "not a JSON object" in exc.value.detail


@pytest.mark.anyio
async def test_structured_rejects_empty_or_whitespace_content(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    for empty in ("", "   \n\t  "):
        llm(empty)
        with pytest.raises(HTTPException) as exc:
            await enhance.run_structured(config, enhance.EnhanceIn(instruction="empty"))
        assert exc.value.status_code == 502
        assert "invalid structured JSON" in exc.value.detail


@pytest.mark.anyio
async def test_structured_rejects_malformed_json(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    llm('{"incomplete": ')
    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured(config, enhance.EnhanceIn(instruction="broken"))
    assert exc.value.status_code == 502
    assert "invalid structured JSON" in exc.value.detail


@pytest.mark.anyio
async def test_structured_does_not_salvage_partial_objects(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    truncated = '{"photographs": [{"camera": "close-up", "act": "standing"}], "broken":'
    llm(truncated)
    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured(config, enhance.EnhanceIn(instruction="partial"))
    assert exc.value.status_code == 502
    assert "invalid structured JSON" in exc.value.detail


@pytest.mark.anyio
async def test_structured_uses_normalized_url_model_timeout_and_auth(llm):
    config = {
        "llm_url": "http://assistant.local:1234/v1",
        "llm_model": "test-model",
        "llm_key": "custom-key",
    }
    seen = llm('{"ok": true}')
    res = await enhance.run_structured(config, enhance.EnhanceIn(instruction="test"))
    assert res == {"ok": True}
    assert seen["url"] == "http://assistant.local:1234/v1/chat/completions"
    assert seen["body"]["model"] == "test-model"
    assert seen["headers"]["Authorization"] == "Bearer custom-key"
    assert seen["timeout"] == enhance.TIMEOUT == 300


@pytest.mark.anyio
async def test_structured_image_uses_vision_model_and_validates_image(llm):
    config = {
        "llm_url": "http://assistant.local:1234/v1",
        "llm_model": "test-model",
        "llm_vision_model": "test-vision-model",
    }
    seen = llm('{"look": "casual"}')
    res = await enhance.run_structured(config, enhance.EnhanceIn(instruction="read image", image=PNG))
    assert res == {"look": "casual"}
    assert seen["body"]["model"] == "test-vision-model"
    parts = seen["body"]["messages"][-1]["content"]
    assert parts[-1]["image_url"]["url"] == PNG


@pytest.mark.anyio
@pytest.mark.parametrize("content", ["", "not JSON", '["not", "an object"]'])
async def test_structured_visual_output_must_be_a_nonempty_json_object(llm, content):
    config = {
        "llm_url": "http://assistant.local:1234/v1",
        "llm_model": "test-model",
        "llm_vision_model": "test-vision-model",
    }
    llm(content)

    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured(
            config, enhance.EnhanceIn(instruction="read image", image=PNG),
        )

    assert exc.value.status_code == 502
    assert exc.value.detail["code"] == "vision_request_failed"


@pytest.mark.anyio
@pytest.mark.parametrize("content", [
    "not JSON",
    '{"photographs": [{"other": "value"}]}',
    "Here are the photographs:",
])
async def test_flattened_visual_output_must_contain_usable_lines(llm, content):
    config = {
        "llm_url": "http://assistant.local:1234/v1",
        "llm_model": "test-model",
        "llm_vision_model": "test-vision-model",
    }
    llm(content)
    p = enhance.EnhanceIn(instruction="read image", image=PNG, fields=["camera"])

    with pytest.raises(HTTPException) as exc:
        await enhance.run(config, p)

    assert exc.value.status_code == 502
    assert exc.value.detail["code"] == "vision_request_failed"


@pytest.mark.anyio
async def test_structured_reasoning_fallback_preserves_response_format_and_messages(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "test-model"}
    seen = llm('{"zebra": 1, "apple": 2}', rejects_reasoning=True)
    res = await enhance.run_structured(config, enhance.EnhanceIn(instruction="ordered"))
    assert res == {"zebra": 1, "apple": 2}
    assert len(seen["bodies"]) == 2
    assert "reasoning_effort" in seen["bodies"][0]
    assert "reasoning_effort" not in seen["bodies"][1]
    assert seen["bodies"][0]["response_format"] == {"type": "json_object"}
    assert seen["bodies"][1]["response_format"] == {"type": "json_object"}
    assert seen["bodies"][0]["messages"] == seen["bodies"][1]["messages"]
    assert seen["bodies"][0]["model"] == seen["bodies"][1]["model"]


@pytest.mark.anyio
async def test_structured_non_reasoning_400_does_not_retry(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "test-model"}
    seen = llm('{"error": "bad request"}', status=400)
    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured(config, enhance.EnhanceIn(instruction="test"))
    assert exc.value.status_code == 502
    assert len(seen["bodies"]) == 1


@pytest.mark.anyio
async def test_structured_missing_or_non_string_content_fails_openai_completion(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "test-model"}
    for bad_payload in (
        {"unexpected": True},
        {"choices": []},
        {"choices": [{"message": {}}]},
        {"choices": [{"message": {"content": None}}]},
        {"choices": [{"message": {"content": 12345}}]},
        {"choices": [{"message": {"content": ["not", "string"]}}]},
    ):
        llm(payload=bad_payload)
        with pytest.raises(HTTPException) as exc:
            await enhance.run_structured(config, enhance.EnhanceIn(instruction="test"))
        assert exc.value.status_code == 502
        assert "not an OpenAI-compatible completion" in exc.value.detail


@pytest.mark.anyio
async def test_structured_unconfigured_fails_with_http_400():
    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured({}, enhance.EnhanceIn(instruction="test"))
    assert exc.value.status_code == 400
    assert "Setup" in exc.value.detail


@pytest.mark.anyio
async def test_security_error_detail_never_exposes_api_key_or_bearer_token(llm):
    config = {
        "llm_url": "http://assistant.local:1234/v1",
        "llm_model": "m",
        "llm_key": "sentinel-key-secret-999",
    }
    llm("unauthorized sentinel-key-secret-999", status=401)
    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured(config, enhance.EnhanceIn(instruction="test"))
    assert exc.value.status_code == 502
    assert "sentinel-key-secret-999" not in exc.value.detail
    assert "Bearer" not in exc.value.detail

    llm("internal error sentinel-key-secret-999", status=500)
    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured(config, enhance.EnhanceIn(instruction="test"))
    assert "sentinel-key-secret-999" not in exc.value.detail


@pytest.mark.anyio
async def test_security_error_detail_sanitizes_url_userinfo_query_and_fragment(llm):
    config = {
        "llm_url": "http://sentinel_user:sentinel_pass@127.0.0.1:11434/v1?token=sentinel_query#sentinel_frag",
        "llm_model": "m",
    }
    llm(error=httpx.ConnectError("connection refused"))
    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured(config, enhance.EnhanceIn(instruction="test"))
    assert exc.value.status_code == 502
    detail = exc.value.detail
    assert "sentinel_user" not in detail
    assert "sentinel_pass" not in detail
    assert "sentinel_query" not in detail
    assert "sentinel_frag" not in detail
    assert "127.0.0.1:11434" in detail


@pytest.mark.anyio
async def test_security_provider_error_body_secrets_are_never_copied(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    llm('{"error": "sentinel-body-leak-sensitive-data", "echo": "private info"}', status=403)
    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured(config, enhance.EnhanceIn(instruction="test"))
    assert "sentinel-body-leak-sensitive-data" not in exc.value.detail
    assert "private info" not in exc.value.detail


@pytest.mark.anyio
async def test_security_exception_message_secrets_are_never_copied(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    llm(error=httpx.ConnectError("sentinel-exc-leak-connecting-to-private-backend"))
    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured(config, enhance.EnhanceIn(instruction="test"))
    assert "sentinel-exc-leak-connecting-to-private-backend" not in exc.value.detail
    assert "ConnectError" in exc.value.detail


@pytest.mark.anyio
async def test_security_instruction_payload_is_not_reflected_in_error(llm):
    config = {"llm_url": "http://assistant.local:1234/v1", "llm_model": "m"}
    llm("gateway error", status=502)
    p = enhance.EnhanceIn(instruction="sentinel-instruction-secret-keep-private")
    with pytest.raises(HTTPException) as exc:
        await enhance.run_structured(config, p)
    assert "sentinel-instruction-secret-keep-private" not in exc.value.detail


@pytest.mark.anyio
async def test_historical_run_also_enjoys_error_sanitization(llm):
    config = {
        "llm_url": "http://sentinel_user:sentinel_pass@127.0.0.1:11434/v1?token=sentinel_query#sentinel_frag",
        "llm_model": "m",
        "llm_key": "sentinel-key-secret-999",
    }
    llm("provider error sentinel-leak-123", status=500)
    with pytest.raises(HTTPException) as exc:
        await enhance.run(config, enhance.EnhanceIn(instruction="test"))
    detail = exc.value.detail
    assert "sentinel_user" not in detail
    assert "sentinel_pass" not in detail
    assert "sentinel_query" not in detail
    assert "sentinel_frag" not in detail
    assert "sentinel-key-secret-999" not in detail
    assert "sentinel-leak-123" not in detail
