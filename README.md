# iDev.Gen

Photo sessions for LoRA character models, on top of ComfyUI.

**Model (character) → Session → Shots**, the way a real shoot works:

- the **model** is the identity — its LoRA, trigger word, strength and base prompt;
- the **session** is one *look* — hair, makeup, the place, the light — held
  identical across every frame, plus a **wardrobe** every take starts from;
- the **shots** are the takes that vary: pose, angle, framing, corner of the
  place, and what is worn, with as many variations of each as you want.

Launching a session queues its shots one at a time in ComfyUI, and every
finished image is **moved** out of ComfyUI's output into the session folder.

The wardrobe is written into **every take** rather than stated once above them,
and a take that sets its own wins. That is what lets one shoot open a jacket,
push a top up and end with none of it: stated once, the wardrobe would be
prepended to the very take asking for the jacket off, and a positive that both
describes and denies a jacket keeps the jacket. Written per take, each frame
states its own truth — and the pieces the takes leave alone stay word for word
identical, which is what holds a wardrobe together across twenty photos.

A shot can also be a **reference take**: instead of painting from noise it edits
a photo the session already produced, and its prompt is an instruction
(`remove the jacket`) carrying no trigger, base prompt or look. That is the way
to change one thing while *keeping the photograph* — same face, same pose, same
room. Needs a second workflow (img2img, FLUX.1 Kontext, Qwen-Image-Edit); see
[sessions](docs/sessions.md#reference-takes).

A session is created with a **kind**, which is what turns those two paths into
five jobs the app can actually guide:

| Kind | What it shoots |
|---|---|
| **Photoshoot** | New photos from the look. Text to image, no reference. |
| **Photo edit** | Instructions on one photo: wardrobe off, a new pose, another background. Four expressions come as chips, in the words they were measured in. |
| **Camera angles** | The camera walked around one photo with an angle LoRA. The vocabulary is closed, so the takes are built from a picker instead of typed. |
| **Scene + subject** | Two reference photos into one frame — a character and a garment, a character and a place. |
| **Guided paint** | New photos from the look, with a photograph steering one thing — the clothes, or the body's orientation. Not an edit: the character and the checkpoint stay the session's. |

The kind picks the right workflow (tag your graphs once on the *Workflows*
screen), starts the takes with the right defaults, and prints the one rule that
decides whether that kind works — for angles, *anchor on the widest frame you
have*. See [sessions](docs/sessions.md#session-kinds).

A guided take only works where the line stays silent about the thing the
photograph is there to carry: with the garments written, a wardrobe reference
lands 0 of 9 at every strength, and struck out of the line 3 of 3. See
[sessions](docs/sessions.md#guided-takes).

The kinds are one workflow, not five. **→** on any finished photo continues with
it — the same session switched to that kind, or a fresh session with the photo
copied in as its reference. The photo never leaves the app.

## Saved looks

The **Looks** view (`#/looks`) stores named, versioned appearance snapshots
with optional ordered garment outfits. It exports the selected immutable
version as portable JSON and imports JSON through a reviewed preview and commit;
legacy outfit imports remain catalogue-only until you explicitly start and save
a named look from an imported outfit. Photo staging supports a manual
description or a reviewed assistant proposal when a text assistant and explicit
vision model are configured. Staged photos are look-description input, never
generation references. MiniMax users can select `MiniMax-M3.1-Flash-Preview`
for text and explicitly enter the same ID for vision, subject to provider access;
see [assistant setup](docs/getting-started.md#setup). In **Shared Choices** on a
resource session, load an
exact saved-look version and explicitly replace or keep its appearance and
wardrobe, then review and apply a saved-outfit clothing progression. See
[Saved looks](docs/looks.md) and [session progression details](docs/sessions.md#previewing-a-saved-look-outfit-progression).
The backend also stores immutable automation-profile revisions bound to exact
look content. Accepted ownership spans can keep progressive clauses out of the
constant appearance used by explicit profile-aware session application, which
retains the complete look as source evidence; Unicode spans are validated
against the unchanged source text. Readiness requires accepted source-verified
facts and confirmed inventory. A ready profile supplies per-take coverage from
the matching progression stage with immutable profile and stage provenance;
incomplete profiles preserve manual coverage without claiming derived facts.
Editing derived coverage clears that take's claim and invalidates dependent
preparation, while linked history remains unchanged. At finalization, the
applied profile checks effective positive prompt inputs for canonical garment
wording that conflicts with the applicable worn, aside, or removed stage; the
exact accepted aside phrase remains valid. Derived coverage is composed once,
and the creative writer cannot replace it. Matching is literal: it can flag a
negation or an object mention and miss a paraphrase, so it is not semantic or
pixel verification. The Looks view includes a reusable profile editor for each
exact saved-look version, so ownership and coverage facts are recorded once
rather than per take. Its workflow and manual application are documented in
[Saved looks](docs/looks.md#reusable-automation-profiles); exact profile
read/write APIs are in [the API reference](docs/looks.md#automation-profile-api).
The backend also exposes `POST /api/looks/automation-proposals` for transient,
unaccepted suggestions on exact manual draft content. Photo extraction accepts
an explicit `include_automation` option while preserving its historical empty
request and response. These proposals create no look or profile. Reviewed API
clients can add `request_id` and the four-confirmation `automation` companion
to create a look version and its ready profile revision 1 atomically, with
durable idempotent replay. The Looks editor now shares controlled appearance
ownership, coverage, baseline, and inventory review between pending drafts and
the saved-profile editor. A complete review saves the look and profile in one
request, including manual looks, imported-outfit conversions, photo proposals,
and new versions; no later publication step is required. Photo profile
suggestions are opt-in and remain unaccepted until reviewed. Missing facts and
incomplete inventory stay visible as blockers, with an explicit **Save look
only** action for the ordinary look. If a combined response is uncertain, the
Looks view retains the exact request and UUID in memory for identical replay,
including across editor unmount/remount in the same app tab. Reloading the page
or closing the tab clears that local recovery snapshot, so resolve an unknown
save first. The saved-profile editor keeps its publication, copy-preview, and
history actions. The portable look-v1 format remains unchanged. Saving the
look/profile pair does not create a session, prepare prompts, or start image
generation; Full Auto requires a later, explicit choice in Resources.

In Looks, **Archive** removes a look from active lists while retaining its
versions and session history. Archived looks cannot be edited or selected for
new sessions; the current UI has no restore action. See [Saved looks](docs/looks.md#archive-a-look).

### Full Auto

Full Auto is an opt-in during new guided creation in Resources for an exact
room revision in Ready state, a resolved character/model, a compatible `t2i`
workflow, an exact saved-look version, and an exact ready automation-profile
revision bound to that look. For the selected look version, Resources loads its
sole ready revision by exact identity and digest; multiple ready revisions need
an explicit choice, and no ready revision shows diagnostics. Before consent,
the form displays the complete ordered removal timeline and minimum take count:
all listed clothing and accessories first, each removed in order, an optional
aside state for the last item, then the final empty-inventory stage. At least
one take per stage is required; longer runs distribute the stages deterministically
over the full interval. An appearance-only look has one stage and keeps the
wardrobe empty. The read-only preflight binds model and workflow, stage
coverage, canvas and framing, provider, limits, and expiry. **Generate without
pauses** authorizes preparation, policy review and approval, submission, and one
initial image attempt per take; manual creation remains available.

The automatic review checks persisted evidence; it is not a human review and
cannot certify semantic or image quality. Exact duplicate takes intentionally
stop the run in Review until you inspect and accept that exact set. Acceptance
does not approve the plan or resume generation; choose Resume separately. A
persisted run can continue after browser closure and eligible unchanged work
resumes after a backend restart.

V1 supports compatible text-to-image workflows without mapped reference
inputs or automatically detected `LoadImage` references. Detection is best
effort, so reference and guided-paint workflows remain on the manual path.
Canvas, framing, and coverage guide generation but cannot guarantee visible
feet, anatomy, or garment fidelity. Full Auto allows at most two physical
assistant calls per take, including a compatibility fallback; a lost response
still consumes its call, and this count is not a monetary cap. Failed images
are not automatically rerolled.

Recovery uses persisted status and read-only ComfyUI evidence. Ambiguous
generation requests are not replayed; when targeted cancellation is
unavailable, cancellation drains without global interrupt or queue clearing.
External queue observation can delay dispatch, but does not reserve remote
capacity or guarantee order or exclusivity. See [session setup, eligibility,
and recovery](docs/sessions.md#opting-into-full-auto), [automation-profile
setup](docs/looks.md#reusable-automation-profiles), and the [isolated rollback
runbook](docs/rollback.md).

## Composing from the catalogue

A take can also be **dealt** instead of written: one camera, one act and one
framing out of the measured component catalogue, joined into a line with no
writer request. That is what makes a photograph *evidence* — a written line is a
new sentence every time, so a bad frame says nothing about which part was wrong,
while a composed one is three catalogue entries and can be scored by the blind
judge. `Compose` deals variety; `Fill` takes one cell to its threshold. Trios
that contradict themselves are refused before anything is queued — the frame
reaches the lowest part of the body the line names, so a `waist-up` framing in a
line that names her feet is not a crop, it is a contradiction.

A compose runs in one of two modes. **strict** draws only cells the judge has
verified; **exploratory**, the default, also draws cells nothing has been judged
on yet. Neither draws a dead one. A run that cannot fill the count asked for is
**refused rather than padded with repeats**: every check runs before any
insertion, so a request queues all of its photographs or none, and the 422 names
the largest count that would have worked. On a young catalogue strict is the
mode that queues nothing, which is the table being honest and not the feature
being broken. See [sessions](docs/sessions.md#composing-from-the-catalogue).

## Resource libraries

The resource path keeps complete accepted entries and immutable revisions in the
local SQLite database without changing the legacy Rooms import. The SQLite
resource database path (`/api/resources/...`) preserves accepted source entries
in their original language as private local storage, keeping nested structures
and original strings intact without flattening. The original payload is stored
separately from English translations and derived field coverage.

Lacking a required English translation does not discard or silently translate
an accepted resource; instead, its preparation readiness remains pending until
translated. Source payloads and private translations remain local and untracked;
tracked code, UI, documentation, and tests remain strictly English-only.

Fused scene resources can be stored complete in the resource database and used
through the explicit advanced resource-draft path. Simple automatic scene choice
uses ready structured rooms because one fused description can combine location,
camera, pose, and wardrobe. The Resources view offers **Use advanced editor** to
keep fused prose intact or **Choose a structured scene** to show room resources;
fused prose is never decomposed automatically. Decomposition is required only
when targeting legacy room seeds or measured component catalogue rows.
Unresolved template placeholders in a stored fused scene remain retained in the
source payload, but block final prompt preparation until explicitly resolved.

Resource-based session drafts (`resource-v1`) do not depend on the measured
component catalogue or catalogue cell uniqueness. Deliberate repetition of
cameras or poses is fully supported, and an empty measured catalogue does not
block resource draft creation or preparation. For automatic preparation, the
session inspector flags exact matches across camera, framing, pose, and
expression for review; it keeps the take, so deliberate repeats remain allowed.
A newly completed automatic snapshot with nonempty duplicate flags clears
approval for that plan revision; review the result and approve again before
submitting. Reusing an identical completed snapshot preserves later approval.
See [sessions](docs/sessions.md#resource-plan-preparation).

The app exposes library and exact-revision inspection at
`/api/resources/libraries` and
`/api/resources/revisions/{library_key}/{source_id}/{content_digest}`. Revision
details include provenance, digests, translation, coverage and readiness; a
digest is required so an older revision is never silently replaced by a newer
one.

Imports are two explicit operations at `/api/resources/import/preview` and
`/api/resources/import/commit`. Preview reads and classifies selected JSON files
without writing resource libraries or revisions; it does create private local
attestation metadata required for the one-time commit. Commit consumes the
serialized preview, rechecks the source fingerprints and writes the accepted
set atomically. A changed source requires a fresh preview, and a refresh creates
a new revision while missing entries remain reported rather than deleted.
Required English translations gate readiness; accepted untranslated data remains
inspectable and pending.

The same service is available from the CLI:

```bash
python scripts/import_resources.py preview --selection PATH=LIBRARY_KEY \
  --preview-out preview.json --report-out report.json
python scripts/import_resources.py commit --preview preview.json \
  --report-out report.json
```

The CLI and app produce the same safe report. Report artifacts contain counts,
identifiers, classifications and digests, not source prose or machine paths.
The private preview file carries a one-time local attestation; its signing
secret stays in the configured data directory and is never serialized. It
expires after one day and is consumed by a successful commit, so do not move
or edit the preview between preview and commit.

The browser UI uses the server-owned `/api/resources/import-selections`
protocol; the path-backed import routes and CLI above keep their existing
contract. `SelectionView` reports `open`, `committing`, `committed`, `cancelled`,
or `expired`, with `selection_revision`, expiry, display-only file names and
byte counts, effective targets, preview or committed result, and a sanitized
cleanup warning when needed. Only `open` accepts ordinary mutations;
`committing` reports active work. The view never exposes physical paths,
device/inode values, nanosecond timestamps, raw fingerprints, attestation
secrets, staged bytes, or `cleanup_state`.
Selections expire after 24 hours; failed temporary cleanup is reported and can
be retried from the Resources view.

The browser protocol routes and essential requests are:

- `POST /api/resources/import-selections` with JSON `{"request_id":"<UUID>"}`
  returns `201` with a new selection; replaying that ID returns `200` with the
  same selection's current authoritative view, preserving its `selection_id`
  and `expires_at`.
- `POST /api/resources/import-selections/{selection_id}/files` accepts
  multipart form data with exactly one `file` and one client `upload_id`, and
  stages the selected bytes unchanged. It returns `201` with the updated view,
  allocated `file_id`, and revision. Retrying a completed upload with the same
  `upload_id`, filename, and bytes returns `200`. Reusing an active `upload_id`
  returns `409 idempotency_conflict`; reusing a completed ID with a different
  filename or bytes returns the same `409` conflict.
- `PATCH /api/resources/import-selections/{selection_id}/files/{file_id}` sends
  JSON with `expected_revision` and at least one of `effective_library_key` or
  `effective_auxiliary_kind`; it returns `200` with the updated view.
- `DELETE /api/resources/import-selections/{selection_id}/files/{file_id}?expected_revision=N`
  removes that staged file and returns `200` with the updated view.
- `POST /api/resources/import-selections/{selection_id}/preview` sends JSON
  `{"expected_revision":N}` and returns `200` with a fresh preview and its
  diagnostics, including non-committable results.
- `POST /api/resources/import-selections/{selection_id}/commit` sends JSON
  `{"expected_revision":N,"preview_token":"..."}` for that exact preview.
  It returns `200` with the committed view and canonical result; replaying the
  same commit returns that result without importing again. If another owner is
  completing the same valid commit, it returns `202` with state `committing`.
- `POST /api/resources/import-selections/{selection_id}/cancel` sends JSON
  `{"expected_revision":N}` and returns `200` with the cancelled view.
- `GET /api/resources/import-selections/{selection_id}` returns `200` with the
  current view; status reads also perform lazy expiry and recovery.

Revision-bound mutations must send `expected_revision` equal to the current
`selection_revision`; stale requests return `409 selection_revision_stale`
with the current view. A `file_id` from another selection returns `404`
`file_not_found` without exposing that selection. Invalid targets or auxiliary
kinds, and attempts to commit an unresolved preview, return `422`. Upload file
count (20), per-file (10 MiB), and selection-total (50 MiB) limits return `413`.
Mutations against cancelled, expired, or committed selections return `410`,
except that an exact committed-commit replay returns its recorded result and
status reads remain available. When resource planning is disabled, gated writes
return `503 resource_planning_disabled`; status reads and cancellation remain
available. Cancelling while a commit is active returns `409 commit_active`.
Uploads return their resulting revision, and the browser keeps the highest
received revision while ignoring lower late responses.

Resource readiness is separate from import. The backend revision projection is
`ready` or `pending`; the Resources view turns its safe reasons into next
actions such as **Translate** or **Re-import** and may show an **Imported**
badge beside either state. Missing or invalid required English translations
keep an accepted revision inspectable but pending. Unmapped or malformed source
fields require source correction; importing never starts a translation
request. Only a ready revision can be selected for preparation.

### Resource translations

Foreign-language resource revisions are imported into SQLite with an initial
pending status until authorized English translations are supplied for required
descriptive fields (`label` and `scene_theme` for rooms, `prompt` for fused
scenes). Prompt preparation consumes required descriptive inputs strictly from
the translation sidecar without falling back to source payloads, and omits
untranslated non-English optional prose to prevent foreign script pollution.

The translation workflow provides a two-phase bulk process and atomic single-revision updates:

- **Preview** (`POST /api/resources/libraries/{library_key}/translations/preview`):
  Validates translation maps upfront against authorized descriptive input fields
  for the library's kind. Strictly read-only; does not modify stored resources
  or database records. Computes matching diffs and candidate readiness, returning
  an HMAC-SHA256 attestation token signed by a private key
  (`.resource-translation-preview-key`) scoped to the active SQLite database directory.
- **Confirm & Apply** (`POST /api/resources/libraries/{library_key}/translations/apply`):
  Validates the attestation token and re-verifies library metadata and revision
  fingerprints inside an immediate database transaction (`BEGIN IMMEDIATE`). If
  the library was modified or deleted between preview and apply, an HTTP `409 Conflict`
  is raised to prevent TOCTOU drift. On match, canonical translations are merged
  atomically into the sidecar and stored coverage is repaired so reported preview
  counts match applied updates.
- **Single-revision updates** (`POST /api/resources/revisions/{library_key}/{source_id}/{content_digest}/translation`):
  Allows granular translation updates for individual revisions. Enforces alias
  validation (accepting duplicate aliases when values are consistent, rejecting
  conflicts) and suppresses redundant SQL updates when the sidecar and coverage
  are semantically unchanged.
- **Readiness diagnostics**:
  Readiness reporting uses canonical pending keys (`label`, `scene_theme`,
  `prompt`) and preserves source alias provenance (`source_field = "theme"`).
  Revisions with malformed sidecars remain inspectable in readiness reporting
  with diagnostic `sidecar_error` metadata, but fail closed during prompt
  preparation (`PreparationFieldError`).

The web UI provides a dedicated **Resources** view (`#/resources`):
- **Inventory Browser**: Filter imported resources by free-text and data kind,
  inspect readiness, exact immutable revision identities
  (`library_key` + `source_id` + `content_digest`), and classified field roles
  (`descriptive input`, `selection metadata`, `writer guidance`, `auxiliary data`,
  `unused data`).
  The Studio inventory pairs a revision list with a selected detail. Selection
  stays bound to its exact identity across filters and refreshes; technical
  digests, field diagnostics and payload inspection remain available. See
  [resource inventory](docs/sessions.md#resource-inventory).
- **Import Preview & Commit**: Input source file selections, run a preview to
  verify all outcomes (`new`, `unchanged`, `updated`, `unresolved`, auxiliary,
  duplicates, missing), and commit verified sets into SQLite. The separate
  **Imported** badge records that a revision was just imported; readiness still
  determines whether it can be used. A temporary cleanup warning belongs to the
  import selection; **Retry cleanup status** reloads that selection and retries
  its existing lazy cleanup.
  The Studio import surface separates file selection, Preview outcomes and one
  explicit **Commit Import** action. Responsive file/report tables retain exact
  identities, with expandable safe technical reports and focused error recovery.
  See [resource import](docs/sessions.md#resource-import-and-preview).
- **Translations & Readiness**: Preview and apply translation maps directly from
  the UI, inspect readiness and diagnostic sidecar errors, and follow the
  displayed next action: translate missing required fields or correct malformed
  source data. (Single-revision translation updates are available via the HTTP
  API, not in the Resources UI.)
  Source-backed translation review keeps original and saved values alongside drafts,
  exact revision identities and correction diagnostics. Preview projections remain
  separate from live readiness; application always requires explicit confirmation.
- **Start Session**: A ready room's **Create session** opens a guided form to
  create a `resource-v1` draft using the selected character and exact revision.
  Fused scenes retain **Use advanced editor** and **Choose a structured scene**;
  other resource kinds keep their existing expert paths.

For authoring-v1 plans, `GET /api/sessions/{sid}/plan` returns a
`shared_summary` shown before take preparation. It shows saved look and initial
wardrobe values with their origins, plus authorized descriptions from selected
rooms and fused scenes. Empty values add no constraint and do not hide scene
descriptions. The projection needs no assistant call and exposes neither full
resource payloads nor raw translation sidecars. In **Shared Choices**, users can
edit these values or record an empty choice; Automatic mode also offers an
explicit shared-suggestion request and edited-value acceptance. Proposals stay
pending until explicitly accepted through the operation CAS; users may edit or
clear proposed values before acceptance. An identical retry replays the saved
acceptance after a lost response. Suggestion requests and acceptance
do not prepare, approve, submit, or run generation. Automatic preparation is
available from Review; it remains separate from approval, submission, and Run.
See
[sessions](docs/sessions.md#shared-session-summary).

`POST /api/sessions/{sid}/plan/apply-look` applies one verified saved-look
version through the plan revision CAS. Its closed request names `look_key`,
`version`, and explicit `replace` or `keep` decisions for the effective fields;
the server loads the immutable snapshot and never accepts browser-supplied
appearance or garment content. Appearance-only looks preserve the wardrobe;
when that wardrobe still has `saved_look` origin, the request must explicitly
keep it and the server records it as a user override. The operation returns
`409` for a stale revision or generated continuity freeze, and `503` when
resource planning is disabled. See
[applying a saved look](docs/sessions.md#applying-a-saved-look).

`POST /api/sessions/{sid}/plan/refresh-resources` checks the current revision's
ready, unlinked resource evidence and persisted adaptation sources. A no-drift
retry leaves the revision and database rows untouched. Confirmed drift advances
the revision while preserving the saved creative plan and frozen workflow
binding, invalidates affected work, fences active authoring, and copies only
verified unaffected authoring snapshots. The response lists affected takes and
required preparation; it never calls an assistant, approves, submits, or runs
generation. Plan saves and refreshes return HTTP 409 and roll back if copy-forward
finds a conflicting destination snapshot or adaptation. See
[sessions](docs/sessions.md#refreshing-resource-dependencies).

For `resource-v1` sessions, Library cards and session detail show the plan-owned
look and initial wardrobe; those values also back look/wardrobe search. A
missing plan shows its diagnostic instead of substituting legacy session
values. Review shows saved effective choices, including explicit empty values,
and preserves submitted history from its saved snapshot. Expand a take to
inspect its final prompt, provenance, writer request/output, and duplicate
evidence. Before saving plan edits, a confirmation lists affected work and
retained generated history. **Refresh Resources** explicitly checks dependencies
through the revision CAS and reports affected takes and required preparation;
it does not prepare, approve, submit, or run generation. Review approval,
**Submit Test Selection**, and **Run** remain separate actions. See
[resource session review](docs/sessions.md#reviewing-and-saving-a-resource-plan).

Automatic authoring-v1 plans expose persisted operation controls. `POST
/api/sessions/{sid}/plan/authoring/operations` records or replays a claim;
the status route reports ordered progress, while the `cancel` and `resume`
routes request cancellation or claim eligible remaining work under a new
fence. A succeeded shared-suggestion result can be reviewed through the
`accept` route, which applies the accepted values through plan CAS and replays
the saved result after a lost response. `can_cancel` and `can_resume` report
current action eligibility. Startup and status reads recover stale ownership.
New `shared_suggestions` and `prepare_takes` claims, and eligible resumes,
launch configured assistant work in the background. Shared-suggestion
proposals request only missing `look` or `initial_wardrobe` values from model
context, the brief, and authorized scene descriptions; they appear in operation
status without changing the plan. Reviewed values, including edited or empty
ones, apply only through `/accept`.
New `prepare_takes` claims reject stable take IDs already submitted in an earlier
plan revision with `409 authoring_inputs_stale`; omit them and choose pending
takes. Current-revision ready or generated snapshots remain reusable, and the
original terminal request can still be replayed.
Cancellation and stale inputs fence worker output. `SessionView` exposes both
operation kinds in its existing panel. Automatic Prepare/Continue uses ordered
batches of at most 20; progress, Cancel, and Resume follow the operation view's
server-reported state and action flags. Polling does not renew the lease, and
`409 authoring_active` adopts the existing operation across kinds. The browser
stores only recovery hints; server operation state and prepared snapshots
remain authoritative. Terminal preparation reloads the saved plan and reviews
while staying in Review; it never approves, submits, or runs takes. Exactly-once
remote billing after response loss is not guaranteed. See
[authoring operation claims and controls](docs/sessions.md#authoring-operation-claims-cancellation-and-resume)
for the request, acceptance, recovery, and response contract.

From a model, **+ New session** opens Resources with that model selected.
Choosing **Create session** on a ready room opens a write-free form with the
character and exact room revision selected, a photo count defaulting to 12 (integer
1–500), an optional brief (up to 2,000 characters), and authoring mode, workflow
override, four variation locks, and look and initial-wardrobe overrides under
**Advanced**. The mode defaults to Automatic when a text assistant is configured
and Manual otherwise. Without one, the form links to **Configure assistant**,
and Automatic remains selectable while synthesis is unavailable.
The character's default workflow is used unless overridden; if none is set, the
form links to assign one on the character page or choose an Advanced override.
**Create guided session** creates the draft and opens it. If the result is
unknown, **Retry creation** resends the same request ID and frozen body. HTTP
201 creates the session; HTTP 200 replays its stored result, and both navigate
from the validated response. A decoded stable 4xx error unlocks correction;
`409 idempotency_conflict` requires **Start a new creation attempt** with a new
request ID. Network or 5xx errors and malformed or unreadable responses leave the
outcome unknown. The retry snapshot lives only in the open form and is lost on
browser reload. Creating a draft does not approve prompts, submit takes, or run
generation. **Advanced → Session canvas** can override the canvas for this
session; leaving the override off inherits the character's current dimensions.
The custom starting size is 768×1360. An override requires both dimensions as
positive integer multiples of 8, participates in request replay identity, and
does not change the character. The selected ComfyUI graph and available GPU
memory can impose practical size limits. **Legacy session** still opens the
measured-catalogue composer.
Omitting `composition_mode` remains backward compatible and creates a legacy
session; existing legacy sessions are not migrated, and disabling
`resource_planning_enabled` leaves the legacy entry available. See
[resource-based session drafts](docs/sessions.md#resource-based-session-drafts-resource-v1).

### Database backup and operational rollback

Before starting a rollback-compatible older binary, create a verified, WAL-consistent snapshot of the current SQLite database:

```bash
python scripts/backup_db.py --json
```

The report must contain `"status": "ok"`; record the reported target. The utility uses SQLite's online backup API, checks `PRAGMA integrity_check`, and publishes the backup atomically. It copies database records only; rendered images under `<data folder>/sessions/` are outside the database.

Full Auto rollback requires a separate pre-upgrade restore, matching config and
photos, settled upgraded work, and disjoint restored data. Keep the upgraded
database and images intact, then run the read-only preflight from the recorded
upgraded checkout, passing the recorded older source revision as `--runtime-root`.
See the [Full Auto rollback runbook](docs/rollback.md); the check refuses unsafe
inputs and never starts the older release.

With the flag off, resource-planning writes return HTTP 503. Existing reads, operation status/cancel, and submission or execution of already approved snapshots remain available. The existing path-backed import and legacy garment/outfit import keep their prior behavior. See [session rollback procedure](docs/sessions.md#operational-rollback-and-disabling-resource-mode) for the required order and compatibility boundary.

Disable the current process with `PATCH /api/config`, sending the complete current `ConfigIn` configuration plus `"resource_planning_enabled": false`. The endpoint replaces the configuration file, so preserve every current writable field. `GET /api/config` reports the persisted value; it does not prove the effective flag is off when the process has an environment override. An enabled `IDEVGEN_RESOURCE_PLANNING_ENABLED` override takes precedence, and exporting a variable in a different shell does not change an already-running process. If the running process inherited an enabled override, stop the current schema-capable process normally, start that version with the override set to `0`, and repeat the rollback procedure from the backup step.

While disabled, enumerate active authoring operations across sessions through a local read-only SQLite connection to `<current data_dir>/idevgen.db`:

```sql
SELECT session_id, operation_id, plan_revision, state
FROM authoring_operation
WHERE state IN ('active', 'cancel_requested')
ORDER BY session_id, created_at;
```

For each `active` operation, send `POST /api/sessions/{sid}/plan/authoring/operations/{operation_id}/cancel` with JSON `{"expected_revision": N}`, replacing `N` with the row's `plan_revision`. Then poll `GET /api/sessions/{sid}/plan/authoring/operations/{operation_id}` until it is terminal (`succeeded`, `failed`, `cancelled`, or `expired`). `cancel_requested` is still active work; wait for a terminal state before stopping. A cancelled in-flight response must be discarded without a plan or result write.

Verify the guarded route on the live process with `POST /api/sessions/{sid}/plan` and JSON `{"expected_revision": N, "plan": {}}`, using the current plan revision. It must return HTTP 503 before plan validation; HTTP 422 means the effective gate is still on and the downgrade must stop. Also confirm `GET /api/config` reports the persisted flag as false and the read-only query returns no `active` or `cancel_requested` rows. Then stop the current process through its normal shutdown path and wait for it to exit before starting the rollback-compatible binary. Keep the flag disabled while inspecting plans and snapshots. Re-enable writes only with a binary that understands the closed authoring schema.

A binary that predates this flag cannot be protected by it and must not write to the upgraded database. Restore the separately verified **pre-upgrade** backup before starting such a binary; the backup created immediately before downgrade contains the upgraded database and serves as a safety snapshot, not as that pre-upgrade restore point.

## Models

**Models** shows compact character cards with a LoRA preview, name and session
count. Missing previews remain visible as a placeholder; they do not prevent
editing or session creation. The detail view groups identity, workflow and
generation defaults, and prompt defaults. **New session** opens resource-based
setup; **Legacy session** retains the original manual creation flow. See
[models and defaults](docs/models.md).

## Sessions

**Sessions** provides a compact list across models, with name/model identity,
status, completed photos and creation dates. Search by name, look or wardrobe
using Enter or **Search**; **Clear search** restores the newest-first list.
Unnamed sessions display their ID without renaming stored data. Session names
are direct links, and the table becomes cards on mobile. See the
[sessions list](docs/sessions.md#sessions-list).

## Library

Sessions are reachable through the model that owns them — **Library** lists
them across every model. Each session carries free-text **tags** edited on the
session view; the library has a search box (matches the name, look and
wardrobe) and the tags currently in use as chips. For `resource-v1` sessions,
the look and initial wardrobe come from the saved plan. Tags survive a session
being cloned, and are matched whole: a query of `night` lists a `night` session
and not a `nightclub` one. See [sessions](docs/sessions.md#tags-and-the-library).

The Studio gallery keeps full session names and tags readable, including long
unbroken text, and shows complete, uncropped photos in lazy-loaded portrait
covers with visible missing/error states.
Search updates after 250 ms; tag filters remain available across searches.
Loading, empty results and retryable errors are distinct. See
[library behavior](docs/sessions.md#tags-and-the-library).

## Slideshow

**Slideshow** plays the keepers across every session in a random order, full
screen, advancing on a timer. Read-only: it shows photographs and changes
nothing. Three settings ride in the URL — `interval` (seconds, 1–60), the
inclusive `min_rating` threshold (0–5) and `lookahead` (1–10 photographs
decoded ahead of their turn). Defaults fall back to a working slideshow when a
value is absent, out of range or not a number.

The threshold and the interval also have labelled pickers below the
photograph, so a phone never has to edit a query string; changing one writes it
back into the URL, so a home-screen shortcut keeps carrying the configuration.

`min_rating=0` is what makes the screen useful on day one: every finished,
un-rejected photograph is unrated at first, and the bar with thirteen
photographs in it is what the same screen looks like once a few sessions
have been rated. The studio viewer separates complete photographs from its
labelled controls, contains keyboard focus, and distinguishes loading, empty
sets and retryable errors. Opening Slideshow retains its existing automatic
playback; fullscreen still requires an explicit button action. See
[slideshow](docs/slideshow.md) for the full page.

## Run it

```bash
start.bat
```

Opens <http://127.0.0.1:8777>. The first run creates the virtualenv, installs
dependencies and builds the frontend.

Development (frontend hot reload on port 5273):

```bash
npm --prefix frontend run dev
```

### Reaching the app from a phone

`start.bat` binds loopback only, which is the right default — a copy of the
app on a public repository should not, by default, listen on the network.
To open the app on a phone on the same network, run **`start-lan.bat`**
instead: it prints a warning that the whole app is being exposed with no
authentication, then binds every interface. Anyone on that network can read
the photographs, delete sessions and queue generations; use it on a trusted
network only. The phone's address is shown when the server starts — type it
into the phone's browser. See [slideshow](docs/slideshow.md) for the
full-screen mode and the settings that ride in the URL.

## Setup

Open **Setup** under **System** in the navigation on first run. *Detect from ComfyUI* asks the
running instance which path it was launched from and fills the folders in, so
nothing is tied to a particular ComfyUI distribution — portable, git clone or a
model manager all work. Fix anything it gets wrong and save.

Settings land in `config.json`, which is **not in git** (it holds absolute paths
from your machine) and is created from `config.example.json` on first start.
Editing that file by hand is still fine; restart afterwards.

Setup groups connections and storage, the optional assistant, and current status.
The API key is hidden by default; **Show** and **Hide** only change its visibility.
Its storage and saving behavior stay the same. Clear the field and Save to remove
the saved key. See [UI foundations](docs/ui-foundations.md) for the scoped design patterns.

**Test text model** sends the current endpoint, model ID, and key from the form,
including unsaved edits, and shows a short text-only completion. A hosted
provider may bill for the request. This checks text only; photo requests still
require the separately configured vision model. You can type a model ID without
listing models, and local endpoints do not need an API key.

| Key | What it is |
|---|---|
| `comfy_url` | ComfyUI's API. |
| `comfy_output_dir` | The folder ComfyUI saves images into. Required — sessions refuse to run until it points somewhere real, and the contextual header says so. |
| `lora_dir` | ComfyUI's LoRA root. Optional: it only powers the `<name>.preview.jpeg` thumbnails model managers store next to each file. |
| `data_dir` | Where the database and the sessions live. Relative to the repo unless absolute. Put it on a drive with room: each session is hundreds of MB. Changing it needs a restart. |
| `llm_url` | Optional. An OpenAI-compatible endpoint for the prompt assistant — a local Ollama or LM Studio, or a hosted one (`https://api.minimax.io/v1` and friends). Empty turns the assistant off. *Find an assistant* in Setup probes the usual ports and fills it in. |
| `llm_model` | The model that writes. Setup lists what the endpoint has, biggest first. |
| `llm_vision_model` | Optional overall, required for photo requests. Photo requests use this model only; there is no fallback to `llm_model`. Setup marks detected vision support only when the endpoint reports it; otherwise enter a provider-supported model ID. |
| `llm_key` | Optional. Only a hosted endpoint needs one. |
| `room_libraries` | Optional. List of room libraries for session looks (each entry has `name`, `seed_file`, `enabled`, and `weight`). Defaults to `candid-rooms-seed.json` (the shipped nine rooms). An import adds its own entry here in the same operation that writes the seed. The `weight` multiplies onto each room's own weight in the random draw — how much of the draw the whole library takes, against how often one of its rooms comes up among its neighbours. At `0` the library is never drawn from and its rooms stay pickable by hand, which `enabled: false` does not: that hides them. |
| `room_word_budget` | Optional, default `200`. The longest room, in words, a compose will accept; over it the run is refused naming both numbers. **It refuses nothing anybody has** and is meant to: sessions 395-400 varied room length alone and the camera arrived 7/10 at 0 words rising to 10/10 at 176, which is the opposite of a length cost. The longest room in the imported corpus is 89 words. Keep it as a tripwire for an absurd input — a refusal beats a silent truncation. |
| `checkpoints` | Optional. Sampler settings per base model, keyed by the filename ComfyUI reports: `steps`, `cfg`, `sampler`, `scheduler`. A session picking that checkpoint is handed them; blank or unknown fields are ignored rather than reset. Nothing here is app behaviour — it is a fact about the files on your machine, and it is meant to be edited by hand. |

## Rooms

**Rooms** describes the legacy seed import path that populates `room_libraries`
and measured catalogue rows. It is distinct from the SQLite resource database
path (`/api/resources/...`). Give it the folder holding the source JSON and the
path to the translation map beside it; nothing is guessed and no example path is
shipped, because both are paths on your own machine.

The Rooms screen separates the two source paths, the import effects and the
result report. Paths stay in the form after a failure; pending imports lock the
form and block duplicate submissions. Opening Rooms never starts an import.
The report keeps the submitted paths alongside the ordered counts, refusals,
outlying weights and retained verdicts. Full destination details remain available.

Translation coverage is checked before seed writes. An upload with one string
missing from the map writes nothing and lists every uncovered entry, field and
source string. A successful import writes the declared seed files and registers
their libraries in `room_libraries`. Other failures may occur after files or
registry entries have changed: inspect them before explicitly retrying. Retries
are new imports, never automatic replay. See [Rooms](docs/rooms.md).

A **fused** library — one whose entries name a camera position, an act and a
room in a single string — is refused by Rooms and imported by
`scripts/mine_perspective_scenes.py` instead when preparing measured catalogue
rows and room seeds. Stored whole in that legacy context, such an entry is a
room that overrules the line's camera, so it is cut into one row per part first:
the camera and the act land in the component catalogue as unverified rows and
only the room part reaches a seed file. Where every cut falls is read from a
curated map beside the source material, never guessed, and the mining also needs
a family per entry and a judge label per row — three untracked files the operator
writes, all of them beside the corpus and none of them in this repository. The
combination each entry was split into is recorded in
`data/mined-combinations-seed.json` as row keys and fingerprints, no prose, so
the photograph the entry produced can be composed again by name. (This
curated decomposition is required strictly for measured catalogue and legacy
seed outputs; the resource database path stores accepted fused resources intact
without mandatory decomposition.)

## Writing the prompts

With an endpoint set, the app writes the text it has always asked you to write —
and writes it by the rules that are otherwise only in these docs:

  Guided creation retains four initial inputs, with the exact character/resource
  identity beside them and separate optional saved-look, Advanced and Full Auto
  sections. Creation errors preserve inputs and expose explicit recovery actions.
- a **brief** — *“a rooftop at sunset, streetwear, standing, sitting and
  walking”* — fills the look, the wardrobe and as many takes as you ask for,
  none of them repeating what the two boxes already state;
- **🎲** writes the brief too, from the look and the wardrobe a photo was read
  into: a shoot that room and those clothes could plausibly be a frame of, and a
  different one every roll — how fast it moves and how it reads are picked here
  rather than left to a sampler that answers the same question the same way.
  **How far it goes is yours**, from the box beside it: clothed throughout,
  dressed to undressed, dressed to penetration, or explicit from the first
  photograph. The dice roll inside that choice and never across it;
- **🎬 The whole shoot** turns one sentence into a session that goes somewhere:
  *“starts dressed and undresses step by step, keeping the stockings on”* becomes
  N takes **in order** and the N wardrobes that walk beside them, each carrying
  over word for word what the one before it did not change and never naming a
  garment that has come off. Written in rounds of eight and stitched, because
  asked for forty at once an assistant answers thirty-two stubs and spends the
  whole arc by line nineteen — measured, not assumed. A take that still names a
  garment its own wardrobe has put down is outlined in red;
- **👗 Wardrobe per take** does the wardrobe half alone, on takes you already
  wrote;
- **✨** on a take rewrites that one line, as a description for a photoshoot take
  and as an instruction for an edit, and **↩** puts back what it said;
- **📷 Wardrobe from a photo…** reads the clothes out of a photo into the
  wardrobe box — never the look, and never the person, because the character
  comes from the LoRA and another face written here fights it in every frame;
- for **camera angles** it ticks the picker's chips instead of writing prose,
  because the LoRA's vocabulary is closed and prose it drops looks exactly like
  prose it read.

All of it is a suggestion in an editable box. Nothing is generated, queued or
changed by it — see [sessions](docs/sessions.md#writing-the-prompts).

## The canvas

**Canvas** on the model form and on the new-session panel picks the shape a
shoot is painted on: portrait 832x1216 (the default), portrait 4:5, square,
9:16 and 16:9. Width and height stay beside it for anything off the list.

A platform's own pixel size is deliberately not on that menu. **A delivery size
is a crop of a finished photograph, not a canvas** — cropping to 1080x1350 or
1080x1920 costs nothing and can be redone, while shooting it means re-running
the whole session to change a crop. Anything wider than 16:9 is not offered at
all: with a whole body in frame the sampler paints two of her. See
[sessions](docs/sessions.md#the-canvas).

## Workflows

Import your workflow in **API format** (`Workflow → Export (API)` in ComfyUI) and
map which widget drives each slot: base model (so one workflow per family is
enough — the checkpoint is picked per character and per session from a
dropdown), positive/negative prompt, seed, steps, cfg,
width/height, LoRA and its strength, the filename prefix, and — for a graph that
edits an existing photo — up to three reference images, denoise and reference
strength. The mapping is
auto-detected on import (it follows conditioning links, so it works even when the
prompt goes through `FluxGuidance` and friends) and can be fixed by hand in the
mapping editor. The Studio dark layout separates import, saved workflows and
mapping review; rows stack on mobile without dropping node paths or values.
Each mapping shows its original graph value and connection state, read only.
**Anything left unmapped keeps the workflow's own value** — so a workflow
full of exotic nodes still works even if only the prompt is driven.

Give each graph a **kind** while you are there (text to image, photo edit,
camera angles, scene + subject, guided paint): a session of that kind then
offers it, and offers nothing else. Untagged graphs stay offered everywhere, so an existing
setup keeps working untouched.

## Resource session plan preparation

`resource-v1` plans store a versioned preparation snapshot for each
`(session_id, plan_revision, take_id)`. The path to `ready` depends on the plan
mode:

- **Automatic `authoring-v1`** reaches `ready` only through a fenced
  `prepare_takes` authoring operation. The client chooses takes; the server
  validates the assistant response and derives the prompt, effective state,
  versions, provenance, and dependency evidence. It rejects
  `manual_completion` and public raw `preparations/begin` or
  `preparations/complete` calls.
- **Manual `authoring-v1`** uses the validated single-take prepare route or its
  batch equivalent. `manual_completion` can fill only currently unset,
  unlocked creative fields. The server still derives and records the final
  snapshot; client-supplied prompts or evidence cannot create a ready take.
- **Pre-authoring expert plans** are `resource-v1` plans without an `authoring`
  block. Their existing begin/complete and direct prepare compatibility routes
  remain available under their established contract; they do not claim
  automatic-authoring provenance. Legacy sessions keep their existing
  composition and generation routes.

Authoring-v1 plans keep workflow binding, accepted shared choices, look
snapshots, and wardrobe progression under server-owned plan revisions. Generic
plan saves can edit allowed creative fields but cannot forge those evidence
blocks. Ready and generated snapshots are immutable: an identical retry reuses
the saved result, while a different replacement is refused. Invalidated
snapshots also remain immutable history. Reading or reopening a plan reports
completed, incomplete, and historical work without starting preparation or
regeneration.

Persistence failures are returned as errors and leave interrupted work pending
without discarding already completed snapshots.

`POST /api/sessions/{sid}/plan/preparations/submit` submits a `ready` snapshot
to existing shot creation and the serial queue, transitioning the take to
`generated` and recording its linked shot id. Submissions are unique per
prepared revision: retries return the existing shot without creating duplicates.
The shot carries the frozen prompt directly without re-composition. Queue
execution in ComfyUI still requires launching the session with
`POST /api/sessions/{sid}/run`.

Preparation is separate from review and generation. Review the current plan,
explicitly approve its revision, submit the selected ready takes, and then press
**Run** to start ComfyUI work. A ready snapshot alone does not approve, submit,
or generate a photo.

The studio Review table supports keyboard horizontal scrolling on mobile;
Full Auto shows progress separately from authorization allowances and explicit
recovery controls. Prepare, Approve Review, Submit and Run remain distinct actions.

Session photographs use complete-image previews in 3:4 frames. Open a photo to
inspect it in a keyboard-accessible viewer with Previous/Next, Escape and explicit
Close controls. Photo actions retain separate rating, reference, variation,
rejection, reshoot and deletion operations; reshoot and deletion still confirm
their consequences before sending a request.

Plan-level resource field markers identify descriptive inputs used during
preparation; they are informational and do not establish a semantic conflict.
They remain visible after approval. When markers are present, **Proceed to
Generation** requires explicit approval of the current plan revision after all
take reviews load. Stale adaptations or failed review loads still block approval,
and take-level conflicts keep their existing adaptation and finalization checks.

Graph-kind rules govern reference takes and generation submission:
- **Text-to-image** (`reference: false`): submits the full frozen prompt
  without re-composing trigger, base prompt, look, or wardrobe, preserving the
  session checkpoint and character LoRA.
- **Reference edit** (`kind != 'guide'`): runs bare instructions without base
  model, character LoRA, look, or wardrobe, allowing the editing workflow's
  own nodes and reference photo to govern.
- **Guided paint** (`kind == 'guide'`): paints from noise, retaining the full
  composed prompt, session checkpoint, and character LoRA while using the
  reference photo for conditioning.

Each resource take may include optional user-authored **Wardrobe coverage /
detail**.
The text is not inferred from the wardrobe, take, or selected resources. A
non-empty value is added once after that take's effective wardrobe in
text-to-image and guided positive prompts; reference edits omit it with the
other session context. Leaving the field absent or blank preserves the existing
prompt. Saving it uses the plan's
revision check, affects preparation for that take (and dependent automatic
work), and leaves already generated snapshots unchanged. The instruction can
describe intended visibility, but generated pixels remain stochastic and are
not guaranteed to show every requested area.

**Instructional continuity is not pixel-level continuity.** Persisting exact
source revisions, deterministic effective wardrobes, and frozen final prompts
guarantees reproducible instructions and state history across takes, but does
not guarantee pixel-identical images or exact physical garment geometry (button
count, seam placement, fabric drape) across renders. Words describe attributes,
not exact pixels. Visual reference workflows remain available when an existing
photograph must be held while modifying specific elements, but neither reference
workflows nor text-to-image prompts provide pixel-perfect continuity or parity
with external compiled rendering runtimes. Legacy sessions do not use these
plan-preparation routes. See [sessions](docs/sessions.md#resource-plan-preparation).

## How a run works

- The queue is **serial**: one photo at a time, one active session. One GPU.
- A shot is written to the database **before** being queued: a failure leaves a
  row with its error, never an orphan job in ComfyUI.
- The filename prefix is forced to `idevgen/<session>/<shot>`, so nothing
  collides with what you generate by hand in ComfyUI.
- Cancel interrupts the running job and marks the rest as cancelled; *Retry*
  puts them back in the queue.
- **↺ Reshoot** on a finished photo deletes it and puts that same take back in
  the queue with a fresh seed — the row is reused, so the gallery keeps one card
  per take. It is refused on the session's reference photo, which the edits
  behind it need. Nothing else deletes a photo you did not ask to delete.
- **Reshoot below N★** runs ↺ for every finished shot under the threshold in
  one click — same rules, same row, same fresh seed, and a `done` session
  reopens to `draft`. The threshold follows the rating filter (4★ with
  *Picks only*, 1★ otherwise); the button names the count and asks first
  because the photos are deleted.
- **Download picks** and **Contact sheet** beside the rating filter export the
  session's selection — as a ZIP numbered in shooting order, or as a single
  grid image with every frame labelled by its file name.
- A run is refused rather than started when a choice would be silently ignored —
  a base model or LoRA the workflow does not map, a reference take with no
  reference photo. The checks apply to the graph that will actually run: a
  session whose pending takes are all edits never loads the first workflow.
- **⚙ Settings** on a session fixes the workflows and the base model after the
  fact, because that is when a wrong dropdown shows up — see
  [sessions](docs/sessions.md#fixing-a-session).
- **⧉ Clone** shoots the whole session again with the base model and the steps
  changed and everything else — look, wardrobe, takes, composed prompts, seeds —
  identical, so two checkpoints are compared on a shoot instead of on one lucky
  frame. Pick several models in the panel and each one gets its own copy, named
  after it, with its own step count. **Compare with…** above the gallery then
  puts a photo and its twin on one frame under a wipe, and offers only the
  copies of that shoot — nothing else holds the same takes. The pair is the
  take's id, not its seed, so it survives reshooting either side; the wipe says
  when the two seeds have parted. See
  [sessions](docs/sessions.md#cloning-a-session-onto-another-model).

## Component Catalogue & Judging

Prompt components live in the database across three slots (**camera**, **act**,
**framing**) and three manners (**directed**, **candid**, **selfie**). The
**Catalogue** screen (`#/catalogue`) manages them and shows the evidence on each
row — `arrived N of M`, the cell state, contradictions counted apart. The
**Judge** screen (`#/judge`) scores photographs blind against neutral labels,
never against the prompt wording.

The store ships **empty**: press *Import measured seed* once, or composing
and creating legacy sessions refuse until it holds something. `resource-v1`
session drafts do not require the measured catalogue and are not subject to this
refusal or to catalogue cell uniqueness.

Judge separates pass configuration, blind photographs and the final control-agreement
report. Full-frame images, labelled reading controls and keyboard shortcuts work
on desktop and mobile; failed requests retain the current photograph and never
retry a verdict automatically. Session reading removal requires confirmation.
See [Judging](docs/judging.md) for keyboard controls and recovery limits.

Catalogue separates prompt components, base readings and wardrobe imports.
Search narrows the current slot/manner selection without changing stored order;
retired rows stay available through Show retired components. Edits use an
explicit Save, and deletion requires confirmation while backend evidence guards
remain authoritative. See [Catalogue](docs/catalogue.md) for the screen's
operations, recovery and shared-store behavior.

The detail — the reading vocabulary, the two scopes, the pass refusal, the
camera families an act carries — is in [judging](docs/judging.md) and
[sessions](docs/sessions.md#component-catalogue--judging).

## Tests

```bash
.venv\Scripts\python.exe -m pytest
```

Neither ComfyUI nor a GPU is needed: `tests/conftest.py` swaps the client for a
double that writes the PNG where `SaveImage` would, so the queued graph and the
file move are genuinely verified.

- `test_workflow_map.py` — mapping detection (including prompts behind
  `FluxGuidance` and samplers with non-standard names), widget types, and that a
  connected input is never patched.
- `test_api.py` — look expansion, prompt composition (the per-take wardrobe
  overriding the session's, and a reference take carrying neither base nor look),
  seeds, validation, rating, cascading deletes.
- `test_setup.py` — config detection from ComfyUI's launch path, saving and
  applying it live, and refusing folders that do not exist.
- `test_runner.py` — a full run, the real values in the queued graph, reference
  takes going through the second workflow with the anchor uploaded, and the
  failure paths: rejected prompt, execution error, missing file, missing
  reference, cancellation, retry, two sessions at once.
- the rest cover what was measured into the app rather than written into it:
  the catalogue store and its seed, the cell evidence, the crop law, the camera
  plan, the readings, the arrangements and the kiss frames, the database
  migrations, and that no personal data or tracked image reaches the repository.

The frontend has its own: `npm --prefix frontend test`.

Task 8.6's checked-in session API fixture can be checked against a fresh,
isolated backend capture with:

```bash
python scripts/task8_6_fixtures.py --check
```

Use `--write` to refresh the fixture after an intentional API contract change.
For rendered Resources and SessionView coverage against an isolated backend,
follow the [Task 8.6 browser walkthrough](docs/task-8-6-browser-walkthrough.md).

Dev dependencies: `pip install -r backend/requirements-dev.txt`.
The [Windows validation workflow](.github/workflows/e2e-windows.yml) is the only
CI workflow. It runs on `windows-2025` for pushes to `main` and pull requests
targeting any branch: full Python and frontend suites, production build, Node
lifecycle, privacy/source controls, symlink coverage and three isolated 30-case
Playwright passes. Windows is the sole CI acceptance platform; Ubuntu CI is
retired. Required-status branch protection is configured separately; see
[Browser E2E testing](docs/e2e-testing.md).

## Cleanup

```bash
powershell -ExecutionPolicy Bypass -File scripts\clean.ps1
```

Removes only what can be regenerated (`__pycache__`, `.pytest_cache`,
`frontend/dist`). `-Deep` adds `node_modules` and `.venv`. `-Data` also deletes
`data/` — sessions and images included — and asks you to type `DELETE` first.

## Publishing the repo

Kept out of git by design: `config.json` (paths from your machine), `data/`
(database, sessions, images) and build artifacts. What ships is the code,
`config.example.json` and this README.

## License

MIT — see [LICENSE](LICENSE).

## Documentation

[Getting started](docs/getting-started.md) ·
[Workflows](docs/workflows.md) ·
[Sessions](docs/sessions.md) ·
[Saved looks](docs/looks.md) ·
[Judging](docs/judging.md) ·
[Catalogue measurements](docs/catalogue-measurements.md) ·
[Asking for candidates](docs/catalogue-candidate-prompt.md) ·
[Slideshow](docs/slideshow.md) ·
[Browser E2E testing](docs/e2e-testing.md) ·
[Troubleshooting](docs/troubleshooting.md) ·
[Known limitations](docs/known-limitations.md)

Contributing: [CONTRIBUTING.md](CONTRIBUTING.md). Working rules for the codebase,
for humans and AI agents alike: [AGENTS.md](AGENTS.md).

## Status

MVP. Multi-LoRA combinations remain out of scope. Reusable saved looks are
available in the [Looks view](docs/looks.md) and can be snapshotted explicitly
into an authoring-v1 resource session. See [known limitations](docs/known-limitations.md)
for the remaining deliberate gaps.


The [Looks editor](docs/looks.md#conventional-editor-layout) uses the dark studio
workspace with local name search, explicit version navigation, ordered garment
fields, and separate look-only and reviewed automation saves. Narrow-screen
workspace controls preserve the open form while moving focus between list and
editor.

[From Photo](docs/looks.md#from-photo-workspace) separates staged-image preview,
explicit extraction, editable results and review confirmations. Original
extraction remains visible for comparison; a late result is retained separately
if the editor changes while waiting. Staged photos are never used automatically
as generation references.

[Automation profile review](docs/looks.md#studio-profile-review-and-publication)
uses a scoped studio workspace with ownership, coverage and inventory navigation,
inspectable provenance, and distinct draft/server-readiness states. Saved profile
facts can be inspected without replacing a draft. Standalone publication errors
retain draft facts for revision inspection and renewed review; combined saves
retain their separate identical-request recovery.


The [session editor navigation](docs/sessions.md#studio-session-navigation) groups
session identity, photo progress and the five resource-v1 stages in a responsive
studio header. Stage links retain existing review gates and never authorize an
operation; Legacy controls remain separate.


Character, Scene / Constants and Takes now use scoped studio forms with associated
labels, explicit pinned-resource identities and responsive take cards. Take
reordering preserves stable IDs and scoped wardrobe behavior. See
[session editing](docs/sessions.md#studio-character-scene-and-takes-editors).
