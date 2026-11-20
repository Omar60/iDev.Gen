# Project Diary

## Node 26 and Test Redundancy — 2026-11-20

Vitest 4 can leave Node's native `localStorage` in place of Happy DOM's storage.
Give storage-dependent tests a fresh Happy DOM `Storage` and restore the original
descriptor at teardown. This keeps the fix inside the affected fixture and avoids
a Node-wide flag. Select the TAP reporter explicitly when the Windows validator
parses Node test counts. Remove duplicate tests only when a surviving case checks the
same contract and edge conditions. Preserve distinct browser, API, and lifecycle
boundaries even when they exercise related features.

## CI-W2 Windows-first CI — 2026-11-12

Retire duplicate Ubuntu CI without changing the Windows validation script,
suites or audits. Preserve the former all-PR trigger coverage and use the actual
target branch's base SHA, not a hardcoded main SHA, for ancestry and diff checks.
Pin the OS family to `windows-2025`; image updates and dependency patch versions
remain floating. Keep `isolated-e2e` stable for future required-status settings.
Preparing a branch/PR does not establish integration or branch protection.
The earlier platform-specific lessons and acceptance records below are historical.

## Review and Explicit Approval E2E

Review is read-only; Approval is a separate write bound to one plan revision.
Start synthetic fixtures unapproved and let only the owned approval route through
the runtime guard. Delay real FastAPI responses before or after send to separate
backend persistence from UI delivery; verify request sequence, SQLite approval
rows and zero Submit, Prepare or Run writes. Keep stale 409 and transport
recovery explicit. Passing browser tests do not replace the Linux workflow's
inventory and lifecycle checks.

## A2b-D2 Clean Shutdown and Integrity

Bound the actual server completion after a stop request; a timeout in a finally
block after an unbounded await cannot protect that path. Keep process exit,
stream drain, clean protocol marker and physical root cleanup as separate facts.
Forced termination or a nonzero exit must fail even if a marker was printed.

A response guard that fetches through Node can receive injected HTML before the
browser sees it. Compare original build bytes before functional tests and at
document delivery; reject differences without stripping tags or extending the
network allowlist. A correctly rejected contaminated response and clean teardown
do not establish a passing functional browser suite.

## A2b Isolation Gates and Request Barriers

Passing a test body does not pass its fixtures or global teardown. Unexpected
cross-origin requests must remain visible even when blocked; injected browser
content is an environment hypothesis, not permission to allow its host. A dead
owned process and reclaimed port are separate from a clean-stop marker. Keep
those failures distinct until their causes are demonstrated, and stop later
gates rather than hide them behind retries or assertions on UI alone.

Copy and freeze request-barrier options before validation and delivery; retaining
the caller's mutable object can invalidate a validated target. Treat session
folder deletion warnings as fixture failures and retain ownership IDs for safe
recovery. Valid synthetic plans need all required descriptive choices; complete
fixture preconditions instead of weakening the real Prepare contract.

## E2E A2a Navigation and Committed Responses

Delay delivery after fetching the real FastAPI response to distinguish a
committed SQLite write from a browser callback. Assert both persisted state and
exact PATCH counts before releasing the barrier, then preserve newer drafts
through A-to-B-to-A and browser history. Never replace an internal API response
with invented frontend data. Keep writes scoped to fixture-owned IDs and test
foreign IDs, queries, invalid JSON and unrelated rows. Fresh contexts and
fixture cleanup provide separate browser/database isolation boundaries.

## E2E A1 Isolation and Evidence

Set temporary config/data and every writable app path before importing main.
A restrictive HTTPX fake alone cannot block local services: deny raw DNS,
connect and UDP operations too, after creating the runtime event loop.
Windows venv redirectors can change the server PID; directly run the venv's
base Python with `-S` and explicit venv packages rather than weakening identity.
A real Vite build also needs a sanitized child environment and empty owned
envDir so local dotenv and ambient VITE values cannot enter E2E output.

Use exclusively owned loopback listeners for negative HTTP/WS/redirect probes
and count received connections. Reject worker overrides before allocation.
Require clean shutdown evidence and verify owned process/root removal on
failure paths. Keep controls scoped to the harness; they are not an OS sandbox.

Baseline comparisons must include required tracked static assets and prove
the runtime inherited by child processes, not only the npm launcher version.
The initial A1 Node 22 frontend gate reproduced two failures in clean b613474.
A1c/A1d subsequently repaired test isolation and stale Authoring adoption; the
final A1 integration passed 1,007 frontend tests and was committed before A2a. Python and final isolated
Chromium/lifecycle checks passed independently; an intentional failed test and
startup errors still removed the owned process and temporary root.
## Connected Look Automation Group 5 Acceptance

Separate atomic-save and Full Auto tests do not prove their connection. Begin
at the real combined save and verify identities through every materialized
stage and submitted prompt. Use overlapping layers as well as an accessory;
different body regions alone do not demonstrate layering. An aside remains
worn, so fixtures must not describe an item already resting elsewhere. Reuse
the existing canonical progression.

Adapter graph equality and serialized HTTP-body evidence are distinct. Capture
the real client's body at the fake boundary, compare positive-prompt UTF-8 bytes
against preparation and shots, and read receipt counts from persistence. Audits
must fail on disagreement, not print hardcoded counts or return success after
false comparisons. Synthetic outputs never prove pixel fidelity.

Preserve failed full-suite evidence. An existing submission-refusal test takes
its baseline before intentional lease renewal; crossing a second can change
lease fields and fail its no-write assertion. Diagnose against unchanged HEAD
without absorbing an unrelated repair or weakening assertions. The final full
suite passed intact. Report policy-rejected cleanup and unexecuted negative
injection explicitly. Only Group 5 is newly accepted, closing 16/16; stop without
push, sync, archive or a new change.

## Exact Profile Selection and Complete Removal, Group 4

Keep sole-ready discovery opt-in and verify the exact loaded identity before
preflight. Fence both discovery and exact loads across A-to-B-to-A and unmount.
Retaining a selection across Full Auto toggles must not change the editor or
existing-session selector's explicit reset/reload behavior. A hidden attribute
does not override inline display; hide the retained panel explicitly.

Export the existing canonical stage helper instead of recreating removal logic.
Show its complete timeline and minimum even when preflight refuses too few
takes. Independent API tests should preserve the original accessory clause in
the snapshot while proving its exclusion from permanent appearance, then verify
aside and the empty endpoint with exact and longer deterministic intervals.

The Tester usage limit interrupted reporting, not the completed Python suite.
Recover complete logs and verify source freshness before repeating expensive
gates; disclose the missing wrapper exit code rather than inventing it. Only
4.1-4.2 are accepted; Group 5's connected submission/browser journeys remain.

## Integrated Review Group 3 Acceptance

Accept a combined result only when it matches the frozen request, not merely
internally consistent returned identities. Preserve unresolved requests across
SPA remount and document the local-memory boundary. Keep saved-editor actions
and accessibility contracts when sharing controlled inputs. Connected tests
must use real frontend payloads against real HTTP services and a portable
launcher; backend CI must install the already-declared frontend toolchain.

A diagnostic dump followed by an access violation does not prove application
causality. The existing 40-take test passed alone and the final complete xdist
suite passed after omitting the diagnostic dump. Preserve those distinct
outcomes, the user's normal-xdist timing preference and all assertions. Only
Group 3 is accepted; 11/16 tasks are complete and Group 4 remains untouched.
Check continuity wording before sealing the Git handoff: an accepted and
committed group must not still describe its acceptance commit as future work.

## Integrated Review Identity and Recovery

Share controlled review inputs without moving saved-profile publication,
copy/history actions or their accessibility contracts. Keep row identity stable
while deriving ordered garment indices only at proposal/save. Validate combined
responses against the frozen request's target, exact successor version and
content, not merely internally consistent look/profile fields. Fence late UI
updates and retain unresolved requests across SPA unmount/remount; document the
current-tab memory boundary rather than claiming durable browser recovery.

Connected Python/frontend acceptance needs a portable Node launcher and the
existing frontend dependencies installed in backend CI; do not add a
Windows-shell assumption or skip coverage. A stalled run under inconsistent
worker permissions does not establish that xdist is faulty. Preserve normal
repository parallelism for the complete gate unless evidence requires a bounded
diagnostic exception. Stop automatic retries when the user takes over a stuck
gate; failed or incomplete runs never justify task marks or an acceptance commit.

## Atomic Look and Profile Acceptance

Keep the existing look allocator, profile publisher and readiness checker under
one outer transaction, including photo evidence and both retry receipts. Cleanup
must remain a post-commit callback; a rejected combined save never falls back to
an ordinary look. Build accepted user provenance on the server and retain the
original suggestion separately from renewed final review.

Independent replay probes caught two required defects. A new look with changed
wording can allocate a different garment key; later replay must use recorded
original reference definitions instead of a mutable catalogue lookup. Durable
request evidence also needs submitted/resolved/destination consistency and a
recomputed input digest, preserving the input profile before canonical ordering.
Both regressions passed after repair. Only Group 2 is newly accepted; browser
integration and connected Full Auto acceptance remain later work.

## Prospective Look Automation Acceptance

Keep draft identity distinct from final saved snapshot identity. Photo models
cannot reliably hash their own generated source; derive that digest server-side.
Authenticate mapping against the exact stored snapshot and resolve reusable keys
from target immutable history before the mutable catalogue. A valid historical
look must not depend on a surviving catalogue row. Sanitize every retained
metadata field, including configured model identifiers, before persistence.

Assistant suggestions carry no acceptance or provenance. Preserve unknown
ownership/coverage and leave baseline/inventory for explicit later review.
Separate ordinary photo validity from automation validity; retry the historical
request only for combined provider-call failure. Independent tests caught both
historical-key and metadata-safety gaps before Group 1 acceptance. Only Tasks
1.1-1.3 are implemented; integrated saving remains a later boundary.

A test helper imported from another module does not import its autouse cleanup.
Track and clean each test's own staged photos explicitly. An ordered reproduction
proved the Group 1 isolation defect before scoped teardown fixed it; preserve
the failed full run separately from the final passing run.

## Integrated Look Automation Planning

A saved profile revision is not proof of Full Auto readiness: appearance
ownership, known state coverage, complete inventory and the inventory-absent
baseline must be accepted together. Propose these alongside look content and
review once before atomic persistence. New garment keys exist only during save;
map prospective ordered references to the final snapshot within that transaction.
Fresh user acceptance uses destination-bound user provenance; reviewed_structured
continues to mean verified copying from an existing immutable source profile.

The existing Full Auto stage arc already removes the confirmed inventory in
order and ends empty, with a last-item aside stage before that endpoint. Reuse
it and test the connected save-to-final-prompt journey. Do not create another
removal algorithm or confuse prompt correctness with image fidelity. Proposal
completion alone is planning evidence; see the accepted Group 1 boundary above.

## Saved Look Archive Tombstone

Use a permanent tombstone to retire a library identity while retaining exact
versions and their dependent evidence. Keep historical reads and receipt replay
available, but fence every path that extends the archived identity. Active Full
Auto work remains valid because its bound rows are not deleted. Since archive
tombstones are intentionally permanent, tests that create one need a unique key
instead of relying on normal row cleanup; otherwise later tests can collide
with the archived identity.

## Full Auto Task 7.5 Visual Acceptance

Inspect actual existing outputs independently and bind them to frozen stage,
prompt and attempt evidence. Output production is separate from pixel fidelity:
the review found feet cropping and a garment mismatch without a contradictory
final accessory prompt. Report obscured regions as unverified rather than
claiming universal coverage agreement. Distinguish bound framing intent, literal
canonical wording and equivalent per-take framing. Resolve different word-count
criteria against the same stored evidence. Keep private source wording out of
the public report, including when explaining a real garment mismatch.

Only 7.5 is accepted after the corrected report and independent gates; overall
delta-scenario/manual acceptance remains Task 7.6. A document-only correction
needs fresh affected checks, not an invented production repair or hidden reroll.

## Full Auto Task 7.4 Live Recovery

- A legacy room selector is not proof of an eligible resource-v1 room. Resolve
  the exact ready resource revision before proposing live Full Auto inputs.
- Windows ComfyUI history may return backslashes for a relative output folder.
  Normalize separators for correlation while rejecting traversal, drives and
  absolute paths; retain graph, server and metadata checks before adoption.
- Full-body normalization changes the effective plan, not the original request.
  Resume must authenticate raw selection against its immutable creation receipt
  and compare current effective inputs against the current grant, including
  after renewal. Do not remove continuity checks to hide normalization drift.
- Preserve failed live recovery and interrupted gates as evidence. Supported
  Cancel/adopt/Resume retained the original image and completed only remaining
  initial attempts; the final independent full suite passed after both repairs.
- Inspect only selected non-secret configuration fields. A faulty sanitizer
  exposed a provider credential in a tool output; operator rotation remains
  necessary even when the user authorizes continuing before rotation.
- Protocol success is separate from visual acceptance. Only 7.4 is accepted;
  initial/intermediate/final image fidelity belongs to 7.5.

## Full Auto Task 7.3 Gate Acceptance

Treat a gate-only task as verification, without manufacturing a runtime change.
The independent full project-venv suite passed 3,573 tests with two skips and five
warnings; frontend passed 667 tests, build and strict OpenSpec also passed.
Retain complete output outside the repository and inspect exit codes and actual
summaries. Quiet pytest output reported no skip reasons; source skip branches
do not establish which conditions produced those markers. Existing warnings are
limits to report, not permission for unrelated dependency or bundle cleanup.
After closure-document changes, recheck their affected content and exact task
scope. Gate success does not complete separately authorized live/visual tasks.

## Full Auto Task 7.2 Recovery Acceptance

Main accepted only Task 7.2 after independent connected journeys, real browser
close/reopen, process restart and the complete post-fix gate passed. A user pause
and resume preserved uncommitted work and internal role separation.
An initial process probe incorrectly required zero assistant retransmissions
after a lost response. Assistant recovery may consume the remaining authorized
call allowance; that does not establish forbidden GPU replay. The persistent
ledger must observe ComfyUI `/prompt` and bind attempt/shot/graph/prefix identity
to prove ambiguous generation recovery. Do not repair production for that false
assertion. Runtime consumed-source drift is distinct from preflight drift and
provider drift; retain explicit coverage of each relevant boundary.

Changed-scope Resume must rebase the current preparation cursor while preserving
historical children, operations, snapshots, grants and consumed reservations.
Authenticate accepted revisions with existing creation/renewal evidence rather
than widening the closed authorization. Current child selection must skip
historical revisions without resetting global batch indices. Revalidate live
enablement and quote time after expensive prefix checks: independent injection
caught a 202 response and four-table mutation after disablement. The repair now
rejects disablement and quote expiry with complete rollback. Zero remaining image
allowance after success is not a derived blocker. Synthetic output demonstrates
protocol behavior, not rendered fidelity. Final independent Python: 3,573 passed,
two skipped, five warnings; frontend: 667 passed. Only Task 7.2 is newly accepted.

## Full Auto Task 7.1 Browser Acceptance

Ordinary API fixtures disable the coordinator scheduler; restore the real
scheduler for connected regression and run the rendered UI against an isolated
backend for browser acceptance. Replace only external transports, keeping
request parsing, evidence, review, submission, runner and file handling real.
Use a nonlatest exact saved version and compare every frozen prompt with the
queued graph, not just counts or links. Synthetic output success proves no
visual fidelity. Browser action observation and durable receipts are evidence
when a network counter is unavailable; disclose that observation boundary.

The first full gate failed an unchanged budget-renewal error-code assertion;
isolated/module checks and the final complete suite passed without edits.
Keep the failed gate separate and do not claim its cause or repair. A browser
demo may preserve its temporary tree after shutdown timeout: verify process
and listener termination before removing only that owned tree. Only 7.1 is
accepted; conflict/recovery and live visual acceptance remain separate.

## Full Auto Task 6.5 Documentation Acceptance

Keep README concise and link canonical session, profile and rollback guides.
Documentation must distinguish working navigation from dependency restoration:
Open Resources does not restore an exact missing identity. Profile correction
uses Looks and explicit revision selection. Duplicate-set acceptance neither
grants human plan approval nor resumes generation. Partial layers do not certify
full coverage, subregions or rendered fidelity.

Internal workers initially hit the usage limit before producing work; the
user restored capacity and authorized retry. Executor then changed only public
documentation, and independent Tester accepted the real diff with complete
Python, strict OpenSpec, privacy/control and link checks. No runtime behavior
changed, and section 7 acceptance remains separate.

## Full Auto Task 6.4 Transfer Contract

Persisted Cancel intent and verified settlement already define the transfer
boundary. Reuse them rather than adding a second transfer state machine.
Historical Full Auto policy approval is separate from explicit manual review
approval; enabling manual controls must preserve that distinction and unresolved
attempt fencing. Navigation alone supplies no new authorization.

Main review rejected hiding Retry in every Resource session: preserve the
existing manual retry contract rather than adding a new approval rule. After
repair, independent tests proved manual Prepare/Approve/Submit/Run after
settlement, unresolved terminal fencing, and zero-write rejection of policy-only
manual submission. Complete Python (3,558), frontend (667), build, strict
OpenSpec, privacy and diff gates passed. Only Task 6.4 is accepted; real
generation and broader integration acceptance remain separate.

## Full Auto Task 6.3 Control Integration

Main accepted Task 6.3 after independent review of the repaired diff: 659
frontend tests, build, strict OpenSpec, 46 privacy/control checks and the complete
3,558-test Python gate passed. Review caught missing renewal access, insufficient
receipt validation, hidden renewed budgets and shallow UI coverage; Executor
repaired these and Tester rechecked. Keep uncertain UUID requests frozen and
show exact added authority before renewed consent. Manual dispatch transfer
remains a separate Task 6.4 boundary; no live generation was authorized.

An explicit pause interrupted intake before implementation; resume keeps the
same one-task acceptance scope and internal role separation. Full Auto action
receipts are partial historical responses, so UI controls must refresh current
server discovery and fence stale responses rather than treating replay as new
progress. A private paused-edit service is not an available HTTP remedy;
verified cancellation settlement permits normal edits and same-run renewed
scope consent without adding a separate editing protocol.

## Full Auto Task 6.2 Consent Boundaries

Keep read-only preflight separate from the single creation authorization. Bind
exact look/profile identities, fence superseded responses even across A-to-B-to-A
selection changes, and retain the frozen request after an unknown creation
outcome. Changed consent needs another explicit click; committed replay must
not refresh its original request. Display every wardrobe stage, including aside
and final states, rather than only stage numbers or coverage. Verify the full
stage count and deterministic take intervals before showing consent. An
appearance-only look remains one constant stage without an invented no-clothing
sentence. Preserve SQLite version identities through browser transport.

Independent review exposed acceptance of truncated stage summaries; the repaired
validator and its regression retain all-stage authorization. Keep test fixtures
faithful to the actual insufficient_stage_count envelope.

The first full Python gate failed an existing unchanged-row review test whose
snapshot precedes an explicit lease renewal. A controlled second-boundary delay
reproduced it in pristine HEAD with assertions intact: lease_started_at,
lease_expires_at and updated_at changed after the baseline. This proves the
preexisting temporal test defect, not a Task 6.2 repair. Preserve its failed
gate separately and require a final complete passing suite without weakening it.
The second complete system-Python gate failed an existing 25ms runner-heartbeat
assertion; isolated HEAD/current and interpreter comparisons passed, so its
full-suite scheduling cause remains unproven. The final complete project-venv
gate passed unchanged with 3,558 tests and two skips; it proves acceptance, not
a repair of those unrelated failures.

## Full Auto Task 6.1 Profile UI Boundaries

Keep source version/profile identity explicit throughout editing and readback;
identical permanent projections do not prove identical profile revisions.
Visual selection must retain exact Unicode scalar text and show the joined
projection before acceptance. Scope no-coverage assertions to selected states.
Same-version state equivalence is a new user assertion; cross-version reuse
requires unchanged same-state identity/wording and preserves reviewed provenance.
Changing a source selection must invalidate confirmed previews and in-flight
results. Preserve legacy helper response shapes while extending explicit mapping
requests. Independent stale-preview and legacy-shape regressions both passed
after repair; only the final complete suite establishes acceptance for Task 6.1.

## Full Auto Task 5.8 Rollback Boundaries

Reuse the online SQLite backup and restore exact pre-upgrade bytes separately;
an old runtime does not obey future schema markers. Record source provenance
and require a stopped process operationally rather than claiming a filesystem
preflight proves those facts. Run the new command from upgraded source while
resolving old launch paths against the recorded old runtime root.

SQLite mode=ro can create transient WAL/SHM source files. Inspect private copies
and observe original paths while connections are open, not only after closing.
Directory aliases can hide upgraded hardlinks outside the visible tree; reject
aliases and compare file identity for data and config. Terminal session/run
labels do not settle orphan running shots or incomplete admission receipts.
Preserve known terminal failures without treating risk acceptance as settlement.
Independent probes exposed five gaps; repaired source passed the complete gate
and actual historical synthetic startup. Only Task 5.8 is newly accepted.

## Full Auto Task 5.7 External Queue Boundaries

Observe external work before new dispatch without reserving an idle singleton.
Persist the busy poll deadline and preserve FIFO position and admission across
between-shot yielding and restart. A durable deadline needs a deferred scheduler
continuation; protect task-registry cleanup by task identity. Queue inspection
cannot exclude a racing external client or promise remote fairness.

Start the execution timeout at corroborated owned running evidence, without
charging the preceding poll interval. Completed history can arrive without a
running observation. Preserve uncertainty and never replay or globally interrupt.
Validate persisted enum types before set membership and recheck lease time after
the final authority walk before writing. Independent probes caught both gaps.

Keep fixture signature and exact-call-count changes tied to the new boundary,
retaining no-replay and unresolved-outcome assertions. One final-authority probe
initially targeted an unreachable callback; its corrected injection passed.
The final complete gate passed after scoped repairs; interrupted and failing
earlier runs are not acceptance evidence. Only Task 5.7 is newly accepted.

## Full Auto Task 5.6 Retry Boundaries

Risk consent authorizes another attempt; it does not settle the old unknown
attempt or release deletion protection. Keep cumulative attempt consumption and
immutable predecessor grants separate from the initial image allowance.
A matching client prompt ID with incomplete or conflicting queue identity is
unsafe evidence, not proof of absence. Authenticate backend observations and
bind them to the exact request, quote and attempt. Enforce receipt identity and
immutability at the database boundary as well as in the control handler.
Refresh time and authority after action serialization and before every grant,
including known failures: an earlier check can expire inside the transaction.
Independent tests must exercise forged evidence, direct SQL mutations and
clock transitions at the final write boundary.

## Full Auto Task 5.5 Cancellation Boundaries

Keep immutable attempt identity separate from a fresh cancellation-settlement
claim: stopping an owner does not prove remote work stopped. Cancel provably
unsent links in place, retain journaled uncertainty and collect corroborated
completed output without authorizing dispatch. Preserve the physical assistant
fence through response checks and cleanup, rather than just the HTTP return.
Exhausted automatic probes must not make explicit read-only reconciliation
unusable; preserve the cursor while allowing that user-triggered observation.
Startup may continue pending draining, but must not poll blocked cancel intent.
Validate authority after acquiring mutation locks, with fresh time.
Exercise the real HTTP scheduler boundary: synchronous handlers cannot create
asyncio tasks from their threadpool. Capture real functions before fixtures
replace them, restore completed fake history and use thread-safe event wakeups.
Keep these harness errors separate from reproduced production defects.

## Full Auto Task 5.4 Recovery Review

Keep immutable attempt identity separate from current recovery write authority.
Reattach must pass the persisted acknowledgement to history validation rather
than a pre-acknowledgement dictionary. Preserve journaled and admitted sessions
before legacy interruption cleanup, including admission before the first shot.
Destination filenames alone cannot prove ownership after an output-move crash.
Reuse durable read-only outage cursors across restart; missing or contradictory
evidence is distinct from unavailable transport. Prior-epoch evidence must block
instead of being adopted or leaving an indefinite active reconciliation wait.
Workflow-drift fixtures must mutate the actually bound workflow and compare its
canonical digest. An unrelated workflow edit produced a withdrawn false finding.
An independent disk connection exposed a committed run while shared-connection
reads falsely reported it missing. Serialize shared readers with the existing
transaction lock and materialize results before releasing it; the precise
SQLite statement-cache mechanism remains unconfirmed. Refusal baselines belong
after intentional lease renewal. A concurrency probe must observe the actual
read-lock boundary rather than assume it reaches a later transaction wrapper.
Startup selection and coordinator phase guards must both handle eligible wait
states. Verify runner continuation after its unrelated owner releases the slot,
without another restart, new consent, priority theft or premature dispatch.
These repairs passed final independent acceptance for Task 5.4. Retain failed
and interrupted gates separately from the final completed passing run.

## Full Auto Task 5.3 Correlation Review

Independent probes found four gaps after the implementation's focused suites
passed: verified-UUID PNG-only recovery hit an acknowledgement mismatch guard,
queue and history occurrences of one UUID were collapsed despite lack of remote
deduplication, acknowledged history could adopt mismatched graph/marker/output
evidence, and server identity drift after intent did not prevent physical POST.
Require corroboration on the ordinary acknowledged path as well as lost-response
recovery. A corroborated output is distinct from a verified queue acknowledgement;
preserve that distinction in the journal. The repaired tree passed seven
independent cases, including stale-owner output fencing and identity drift after
acknowledgement. The literal unknown-version activation was also corrected.
The final independent complete gate passed 3,433 tests with two skips and five
warnings; the focused gate passed 63 cases, including eleven independent probes.
Two later focused fixture failures required richer fake history and explicit
acknowledgement-versus-output assertions, preserving serial calls and no replay.
Only Task 5.3 is accepted; startup recovery and durable cancellation stay separate.

An idle Executor needs an explicit follow-up dispatch to begin repair; a queued
message alone does not reactivate its turn. Preserve independent failures while
repair is pending and never count an interrupted diagnostic as a passing gate.

## Full Auto Task 5.2 Accepted Journal

Persist attempt identity before queue submission and keep remote acceptance
distinct from local file completion. A missing acknowledgement or expired owner
does not prove nonexecution. Journal construction must not imply that later
correlation, startup recovery or cancellation tasks are implemented.
Existence checks alone do not bind the authorized generation inputs. Independent
probes reproduced live model-settings drift, lease expiry during validation,
stale output-evidence writes and graph inputs captured before an availability
wait. A restored database value does not make an earlier captured graph valid:
compare both current and captured model/settings/workflow evidence at dispatch.
Keep a known queue acknowledgement as attempt evidence after owner loss, while
requiring live authority for output progression and final shot settlement.
The first stale-mapping probe assumed an overlapping positive/negative slot's
result incorrectly; its corrected check observed the actual queued positive.

The first complete gate exposed a new catch-handler regression that cleared
the existing ComfyUI probe cursor on disablement during backoff. Keep journal
preflight blocking local to its boundary rather than broadening shared recovery.
The next complete gate failed the existing session-plan CAS race before CAS
because its resource library was unavailable. Five isolated trials reproduced
that same failure twice on the current tree and three times on clean `da56256`.
This proves preexistence, not its root cause; preserve the assertions and require
a final complete passing gate rather than substitute isolated or baseline checks.
The third gate instead failed an existing assistant-renewal error-code assertion.
A temporary test-only clock injection before the second Resume reproduced
`authorization_scope_changed` instead of `budget_exhausted` on both current and
clean HEAD, with deadline/allowance changes. Keep this temporal baseline defect
separate from the attempt-journal work; no assertion or unrelated code was changed.
The final unmodified complete gate passed: 3,409 passed, two skipped and five
warnings in 841.55 seconds. Independent journal acceptance covered nine cases,
including actual moved-file evidence and rollback of atomic completion writes.
Only Task 5.2 is accepted; remote correlation and restart recovery remain separate.

## Full Auto Task 5.1 Runner and Assistant Admission

Keep shared runner admission separate from immutable per-run admission receipts.
Waiting must not consume a receipt, and lease expiry cannot prove remote GPU
settlement. Release the heartbeat's latest claim and preserve owner-bound running
rows through startup rather than erase uncertainty before journaling exists.

Wall-clock quarantine expiry does not prove a live local assistant POST ended:
an event-loop pause can delay timeout cancellation beyond that deadline. The
independent probe reproduced overlap in current code and pristine HEAD, and the
user explicitly authorized this prerequisite within Task 5.1. Bind a local
completion fence to the physical reservation and database identity, keep it
through asynchronous cancellation cleanup, and preserve durable restart quarantine.
Never replace actual no-overlap or reservation assertions with a larger timeout.

The final full Python gate passed after scoped repairs. Prior failing gates and
unconfirmed multiloop harness causes remain evidence, not repaired claims.
Separate test-fixture setup cost and plan validation from assistant/GPU work when
investigating a large-plan test; percentages alone do not measure individual tests.
The bounded profile measured four real 40-target preparation/recovery cases at
24-38 seconds each, versus 1.62 seconds for synthetic 500-target coordination;
the 500-target first-child checkpoint case took only 0.61 seconds including fixtures.
Measure per-test durations before attributing a full-suite progress pause.
## Full Auto Task 4.10 Deletion Boundaries

Guard supported deletions in the same transaction as dependency lookup, and
protect direct persistence/cascade paths in SQLite. Bind all immutable consent
grants, including renewals, rather than a mutable model default or latest look.
Cancellation intent and a terminal run label alone do not prove remote settlement;
retain conservative admission and linked-shot evidence until journaling exists.

An absent dependency must durably block and fence active recovery. Independent
look-loss and room-revision-loss probes reproduced a projection-only blocker and
a missing room check; both passed after repair. Distinguish missing exact source
identity from changed translation, and never substitute a later revision.
A refused Resume preserves an already terminal epoch: terminal-to-blocked is
outside the allowed transition graph. Keep the missing-dependency diagnostic and
prevent dispatch without reopening it.

Revalidate UUID, epoch and fence inside each lock-held image-move attempt, including
after a sharing-violation retry. Release transactions before retry sleeps and
serialize folder cleanup with allocation to protect reused numeric session IDs.
Retain historical profile evidence and its existing foreign-key restriction.

The first full gate exposed an expiry fixture whose summary changed without
rehashing consent. Repair its digest while retaining temporal injection and
unchanged-reservation assertions. Both initial full runs also failed the CAS
resource lookup test. Pristine HEAD reproduced it in two of five isolated
processes; the final full gate passed unchanged. This establishes preexistence,
not a root cause or repair of the concurrency failure.

## Full Auto Task 4.9 Provider Recovery

Reserve read-only recovery probes before their GET, not after a failed response.
A crash between transport and persistence must consume the probe; reentry must
honor its persisted due time instead of issuing another initial availability read.

Read time after acquiring the transaction and again after authority validation.
Lease validity and authorization expiry are separate gates: a live lease must
not allow a probe after its grant expires. Independent delay probes reproduced
both failures and retained cursor-unchanged assertions through repair.

Classifying a child failure must not bypass its completed-prefix checkpoint.
Adopt only independently validated persisted snapshots before fencing the parent,
preserving public progress and existing recovery/reuse assertions.

Keep malformed prose distinct from structured refusal and preserve consumed
reservations on provider drift. Retry-After is an explicit Resume deadline,
not an automatic retry instruction. Connectivity is not attempt settlement.

Final full-suite evidence passed after two complete runs observed different
concurrency failures outside the changed production paths. An isolated pass
does not replace a complete gate or establish that those races were repaired.

## Full Auto Task 4.8 Assistant Reservations

Read lease time after acquiring the transaction and again at the guarded write.
Owner validation itself can outlast a lease; signed claims do not preserve time.
Independent lock-wait and validation-delay probes must assert injection reachability.

Keep cumulative reservation history distinct from the current grant's usable
total and the next take's allowance. Budget-only consent must bind the displayed
additional calls and reservation counts, including same-timestamp renewal.

HTTPX phase timeouts do not bound total request duration. Full Auto needs a total
deadline around each physical POST, including fallback, to support finite slot
quarantine. Verify actual cancellation with a scaled timer; aging database rows
alone does not test the transport's monotonic deadline. Local cancellation does
not certify that remote provider computation stopped. Preserve manual behavior.

## Full Auto Task 4.7 Ownership Recovery

Lease time must be read after transaction acquisition and immediately before
CAS; a pre-lock timestamp can revive ownership that expired while waiting.
Fake-clock interception must assert it reached the actual context-entry path.
The initial injection harness was invalid; corrected final passing cases do
not establish a pre-repair red run.

Recovery waits for a live child and resumes the same registered expired child.
Creating overlapping replacement batches loses ordered progress and can repeat
physical work. Keep run ownership distinct from the future global runner claim.
Heartbeat checks protect both long I/O and foreground dispatch/write boundaries;
uncertain remote admission cannot be treated as proof of no remote execution.

Runner callback fixtures must carry the admitted claim and preserve once-only
admission and replay refusal assertions when the internal signature changes.
Independent full-suite evidence passed after this fixture repair.

## Full Auto Task 4.6 Control Boundary

Additive creation metadata must join complete-row allocation expectations and
every-write failure injection. A previously green fixture may need stronger
assertions when a new atomic row is added; never hide it from snapshots.
After all repairs, independent full-suite evidence was green before acceptance.

Independent review reproduced private nested receipt content and arbitrary
persisted status values escaping public responses. Validate persisted response
shapes and authoritative target identities, not only top-level field names.
Bind Resume comparison to a client-echoed server timestamp so the displayed
deadline survives elapsed review time; replay exact controls before current
dependency and quote checks. Partial preparation cannot exhaust the whole
run merely because one target was started.

The user paused implementation and tests before independent acceptance.
Preserve partial work and resume from the explicit handoff; do not infer a
passing gate or task completion from unfinished worker activity.

Keep immutable creation consent separate from linked renewal authorizations.
Changed-scope comparison is a consent guard, not an owner capability. Public
controls compute eligibility and settlement evidence server-side; uncertain
durable runner admission cannot prove remote work never happened.

## Full Auto Task 4.5 Submission Recovery

Checkpoint existing links in authorized target order, and validate a recovered
link before recording its missing receipt. Preserve the prepared prompt bytes;
a lost submission response does not justify another shot or recomposition.

Runner admission must compare the ordered receipt IDs with the runner's actual
`ORDER BY id`, not only compare sets or display indexes. Recheck the live flag
and fenced authority after aggregate review, immediately before receipt or
admission writes. A durable admission with an uncertain scheduling outcome
must refuse replay until execution reconciliation exists.

## Full Auto Task 4.4 Review Boundaries

Aggregate review must compare current duplicate tuples as well as validate
historical flags. Keep policy approval separate from human review, and preserve
manual approval-before-preparation and linked no-write replay contracts.

A transaction prevents competing database writes but does not stop time or
feature-flag changes. Recheck authority and enablement after lengthy validation,
immediately before approval, acceptance or shot writes. Strict domain validation
cannot recover types already coerced by a permissive HTTP request model.

## Full Auto Task 4.3 Acceptance

Keep shared ownership guards at service boundaries and preserve safe conflict
mapping through broad HTTP exception handlers. Approval replay must still check
live dependency drift. A paused edit uses existing CAS without widening the old
authorization; legacy runner integration requires later execution machinery.

An isolated passing race test does not resolve a failing full-suite gate. Compare
with pristine HEAD before attributing a concurrency failure to a scoped change.
The existing CAS race also failed in pristine HEAD; its cause remains unresolved.
The final complete suite passed without changing or weakening the race test.

## Full Auto Owned Preparation, Task 4.2

- Profile coordinator work separately from synthetic-provider setup. Share
  immutable inputs only within one authoritative check and retain fresh
  validation before dispatch and persistence.
- Authenticate terminal child reads through their owner. Read the clock after
  acquiring write locks and again before checkpoint writes; a renewal must
  never revive an expired claim.
- A twenty-target checkpoint can still validate a much larger predecessor
  prefix. Count ancestor validation and repeated row scans when evaluating
  bounded work; the child target limit alone is not a runtime bound.
- Separate volume coordination contracts from expensive synthesis benchmarks.
  Preserve representative real-worker, recovery and adversarial coverage, label
  synthetic evidence explicitly, and never report an opt-in benchmark as passed
  when only the coordinator contract ran.
- Reuse the existing bounded worker and immutable preparation evidence; keep
  ordered target/child checkpoints separate from replaceable transition evidence.
- Adopt valid completed prefixes before selecting the next child, preserving
  ready and linked rows. Read child completion from its durable operation row.
- Revalidate adopted snapshots and dependencies inside the checkpoint write
  transaction with a fresh cache. Check current lease time after lengthy local
  validation as well as before it; an earlier valid read is not write authority.
- A complete 500-take fake-provider test has substantial validation cost,
  including its fixture. Do not attribute whole-test duration to the coordinator
  or broaden predecessor caching across mutable dependencies without proof.

## Full Auto Run-State Acceptance, Task 4.1

- Separate immutable consent and control receipts from mutable run epochs;
  historical control replay must precede current CAS and never affect a later epoch.
- Check persisted plan and receipt authority at new-work boundaries. A valid
  fenced owner must still be able to block and release on drift or expiry;
  cancellation reconciliation and safe settlement are not new dispatch.
- Bind cancellation observations to the current durable intent and claim start,
  not just a non-future timestamp. Old-epoch settlement cannot close new work.
- Test SQL authority binding with otherwise valid rows. An unrelated CHECK or
  live-session index can mask a missing receipt/session constraint and create
  a false pass. Preserve full-row refusals and actual transactional races.

## Full Auto Consent Serialization, Task 3.4

- Resolve live configuration after acquiring the allocation transaction;
  passing a dictionary before the lock can preserve a stale consent view when
  a writer replaces it. Both supported configuration writers must share the
  boundary and publish their value only after the file write succeeds.
- A no-write preflight still needs a consistent source view. Reuse the existing
  transaction so an uncommitted translation that rolls back cannot enter a quote.
- Inspect writers as well as the resolving reader: model/workflow PATCH used
  unlocked `db.run` on the shared connection. Wrap those updates in the existing
  transaction. Concurrent HTTP probes need separate portals and a writer-entry
  signal; otherwise a paused async reader can prevent the writer from even
  reaching its handler and conceal the missing lock.
- Test both serialization orders and valid changed inputs, then compare complete
  rows. Keep the seven-day deadline anchored to the quote and receipt replay
  ahead of expiry/dependency checks. New tests ran after the fix; no pre-fix red
  execution was recorded.

## Full Auto Input Binding Acceptance, Task 3.3

- Check mapped widget usability as well as presence: a selected model value
  mapped to an integer seed is incompatible even when disconnected. Preserve
  custom text widgets rather than inventing field-name semantic heuristics.
- State reproduction preconditions accurately. A preflight with no checkpoint
  override proves a map-validation gap, not that the runner applies a selected
  checkpoint. Final acceptance must explicitly select the value under test.
- Reuse recognized reference detection and disclose custom-node limits. Type
  compatibility and prompt instructions do not certify semantics or pixels.

## Full Auto Atomic Creation Acceptance, Task 3.2

- Inspect earlier prerequisite work before adding another implementation.
  Shared candidates and atomic initial persistence already existed; dedicated
  failure/race evidence completed this task without production changes.
- Inject failures after writes, including each coverage row, and compare
  complete persisted rows. Observe all actual mutations so zero-row cleanup
  statements cannot hide an untested rollback boundary.
- Prove both sides of response recovery: rollback permits the same request ID
  to create once, while response loss after commit returns stored bytes without
  a second allocation. Keep initial authorization intent distinct from later
  coordinator/runtime behavior.

## Full Auto Guided Creation Scope, Task 3.1

- Strict request extensions alone would let valid Full Auto requests enter
  the old empty-plan allocator. Resolve the initial snapshot, profile,
  progression, coverage and authorization atomically before allocation.
- Task 3.1 requests every new preflight error although scope comparison and
  eligibility bindings are assigned later. The user explicitly authorized
  those necessary prerequisites within 3.1; later task acceptance remains
  separate. Do not invent a temporary success or unsupported error contract.
- Hash the canonical public consent summary exactly. Put safe request and
  dependency digests inside that summary rather than silently hashing a
  different hidden envelope. Bind model inputs and translations without
  disclosing arbitrary private values.
- Acceptance fixtures must follow the canonical last-garment aside stage.
  A same-second refreshed quote can equal the original current summary; test
  actual quote age and zero allocation rather than incidental inequality.

## Full Auto Prompt Finalization, Task 2.4

- A closed writer field list does not prevent creative values from repeating
  locked coverage. Check the consumed positive composition and each exact
  coverage sentence, not only response keys or the complete coverage block.
- An aside state retains an item's identity without authorizing worn assertions
  in competing sources. Preserve its canonical aside wording separately.
- Revoking derived coverage does not remove wardrobe progression. Identical
  stage wording must not silently bypass source checks or trigger redistribution.
- Independent acceptance exposed these three defects in the first implementation;
  focused green suites alone did not prove the finalization contract.
- Keep the compositor and profile gate on the same authoritative reference mode.
  Literal canonical matching remains limited evidence: it can flag negations or
  object mentions and miss paraphrases; never claim semantic or visual proof.

## Full Auto Coverage Provenance, Task 2.3

- Bind the expected derived stable-ID set as immutable revision evidence.
  Matching marker/row sets alone are insufficient: every ID must also exist
  in the authoritative plan. Missing rows must not silently become manual text.
- Hash accepted ownership spans and exact materialized stage identity, not
  only visible projection or compiled wording. Identical text does not make
  different accepted profile identities interchangeable for copy-forward.
- Version new consumption outside authoring-v1 while preserving historical
  unmarked validation and profile-free digest shapes. Incomplete manual
  profiles remain usable without fabricating derived coverage.
- Persist profile and coverage evidence before copy-forward validation. Manual
  edits revoke new claims and fence active authoring while linked history stays
  immutable. Future Full Auto ownership integrates these boundaries separately.

## Full Auto Coverage Compiler, Task 2.2

- Resolve exact immutable profile identity and accepted readiness before
  compiling stage facts; a client-provided provenance-shaped object is not proof.
- Preserve partial coverage when combining partial layers. Unknown evidence
  remains a refusal even when another layer would fully cover the region.
- The stage-state arc follows canonical removal order and final-item aside.
  Independent multi-garment golden cases protect that alignment; persistence
  and preparation integration remain separate tasks.

## Task 2.2 Intake Blocker

- Both assigned internal implementation and verification workers stopped at
  the Codex usage limit before returning work. Heavy role separation remains
  required; the main must not replace missing Executor or Tester capacity.
- Keep Task 2.2 unchecked and preserve its deterministic compiler acceptance
  scope. A usage-limit failure supplies no implementation or passing evidence.

## Full Auto Progression Candidate, Task 2.1

- Reuse the existing stage arc and event constructor for the initial all-stage
  full-interval candidate; retain manual preview and CAS as separate authority.
- Preserve historical stable-ID events on replay and edits. Comparing stored
  interval endpoints with current first/last IDs would silently invalidate
  legitimate reorder/removal history.
- The pure candidate helper trusts server-owned materialization and is not an
  authorization verifier. Later atomic creation must supply a trusted initial
  plan; internal synthetic metadata alone does not prove Full Auto consent.

## Full Auto Profile APIs, Task 1.4

- Recognize the explicit operation's route before validating its numeric ID;
  malformed IDs still need the same stable error envelope.
- Validation locations can contain arbitrary client dictionary keys. Use a
  fixed safe message for profile application rather than exposing those keys.
- Keep exact profile identity in query/body fields to support legal slash keys
  without changing legacy look routes. Reuse immutable domain reads and plan CAS.
- After an interrupted gate, rerun the full suite on the final tree; an earlier
  focused pass or incomplete log is not acceptance evidence.

## Full Auto Appearance Ownership, Task 1.3

- Keep the complete immutable appearance as source evidence and project only
  explicitly accepted permanent spans. Exact scalar offsets preserve emoji and
  decomposed marks; browser UTF-16 selections must not split surrogate pairs.
- Identical visible projection does not imply identical accepted ownership.
  Freeze exact profile identity after linking a shot, and retain its evidence
  when a profile-free reapplication leaves the source/projection unchanged.
- Validate new exact-profile identity ranges before SQLite binding. A strict
  integer can still overflow the storage boundary.
- Canonical-wording conflict signals are limited lexical evidence. Do not claim
  exhaustive prose understanding, silently delete source text or certify pixels.

## Full Auto Profile Readiness, Task 1.2

- A provenance label is not evidence. Reviewed coverage must resolve an exact
  immutable source profile and match the selected fact; direct user assertions
  bind the destination snapshot and acceptance revision.
- Reusing an aside fact requires unchanged canonical garment wording as well
  as unchanged aside wording. A matching aside phrase alone can conceal a
  changed garment.
- An outfit's all-stage arc ends garment-free, so a covering baseline conflicts
  with that final stage. Appearance-only looks have a distinct constant stage
  and may retain explicitly accepted known baseline coverage.
- The first full gate and a reduced sequence failed the existing concurrent
  plan-resource lookup; the next uninstrumented full gate passed unchanged.
  One isolated clean-HEAD pass cannot establish a cause or prove the race absent.

## Full Auto Profile Persistence, Task 1.1

- Keep automation profiles separate from immutable look snapshots and
  portable-v1. Bind every profile revision to the verified snapshot digest;
  unknown stored facts do not certify automation readiness.
- Bound new version and revision inputs to SQLite integers before queries.
  Independent oversized-integer probes caught an OverflowError and now require
  a controlled 422 refusal without writes.
- Two full-suite runs failed an existing concurrent plan-resource lookup;
  isolated checks and the final uninstrumented full suite passed. Diagnostic
  timing changes and a baseline with different skips do not establish a cause.
  Retain this limitation rather than claiming the race was repaired.

## Resource Conflict Review, 2026-10-07

- A plan-level structural marker records that a resource has prompt-eligible
  descriptive input beside fixed look or wardrobe. It does not prove a semantic
  contradiction. A blanket frontend block made ordinary room-plus-look plans
  impossible to approve because the detector cannot clear markers by content.
- Keep these markers visible through explicit current-revision approval. Retain
  take-level conflict/adaptation and stale-evidence checks; entering Generation
  is distinct from submitting prepared takes or starting Run.

## Task 10.8 Final Gate Evidence

- Record the interpreter actually used by a gate: `python -m pytest` ran on
  Python 3.11.9, while the available virtualenv uses Python 3.12.14. Earlier
  virtualenv counts are not a substitute for this completed run.
- A default suite pass does not execute opt-in historical rollback tests.
  Preserve that collection boundary and the exact symlink skip reason rather
  than claiming broader environment or packaged-binary coverage.

## Task 10.7 Documentation Contracts

- Distinguish replay identity from the returned representation: selection
  creation replay returns current durable state, while guided creation replays
  its stored response. Upload replay also depends on completed versus active
  state and the actual compared filename/bytes.
- A test docstring can promise more than its assertions prove. Trace the HTTP
  body boundary before describing transport guarantees; active-upload refusal
  does not bypass the earlier multipart parsing step.
- Keep preparation authority explicit by mode and separate resumable server
  authoring from the legacy browser writer. Existing verified detail can remain
  canonical behind links; remove obsolete contradictory summaries.

## Task 10.6 Compatibility Evidence

- Separate tests for raw completion and multiresource projection do not prove
  their integration. Connect the real expert begin/complete API to reviewed,
  explicitly submitted work while preserving caller-owned prompt/provenance
  and independently checking server-derived dependencies.
- A generated prepared marker is not proof of a generated image. Capture an
  actual pending linked shot and compare complete rows across retry and a
  permitted future edit; preserve stale-revision refusal rather than extending
  old submission authority.
- Run available opt-in historical rollback tests explicitly. Their extracted
  source-process evidence complements the default suite without establishing
  packaged-binary or real-service behavior.

## Task 10.5 Compatibility Evidence

- Demonstrate compatibility at commit, not only preview: choose the existing
  historical target explicitly, retain the declared identity, and compare
  unchanged/updated/new accounting with the durable immutable revisions.
- Replay after staged bytes disappear is a distinct acceptance boundary.
  Guard canonical import during replay and compare complete library, revision
  and auxiliary rows across cleanup failure, retry and result replay.
- A resolved take adaptation and a remaining plan conflict counter are distinct
  UI facts. Preserve the complete authorized source and separately reviewed
  adaptation; do not call preparation semantic approval or implicit review.

## Task 10.4 Manual Completion Boundary

- Guided takes start sparse, but frontend normalization and manual save persist
  empty creative strings. Check completion against that actual saved payload,
  not only an untouched API draft or a fully filled take. Empty user choices
  must not become established values that prevent manual completion; preserve
  mode-specific authority and existing malformed-value refusal.
- Capture DOM event values synchronously before a functional React state
  updater. The real manual browser journey exposed `currentTarget` becoming
  null inside the advanced-take toggle updater and blanking the rendered app;
  helper/API tests alone did not exercise that browser event lifecycle.

## Task 10.3 Continuation Lessons

- A complete green API regression did not establish a rendered browser journey.
  The first regression fabricated structured request evidence; the demo's real
  provider socket path failed before the required generation gates. Keep those
  evidence boundaries explicit and retain final browser acceptance.
- An immediate HTTP ReadError with a static "gave up after 300s" message is not
  evidence of a measured timeout. Cloned-state success also rejected a proposed
  deterministic predecessor failure; the original transport cause is unconfirmed.
- Use a shared deterministic HTTPX MockTransport for this fake-provider demo
  and regression while preserving production parsing and evidence capture.
  Explicit edited-empty shared decisions preserve the authorized room text;
  do not weaken conservative conflict gates to make the walkthrough pass.


## Decisions and Lessons

- Downgrade safety requires a verified current backup, live disablement,
  terminal authoring ownership, a demonstrated write gate and clean shutdown.
  Config readback alone does not prove effective disablement: an inherited
  enabled environment override wins over persisted false. Restart the current
  schema-capable version disabled and repeat the procedure before downgrading.
  A pre-flag version requires a distinct verified pre-upgrade restore point.
  Demonstrate unknown-metadata loss with the actual old normalizer and a valid
  new plan; keep local-history integration opt-in so shallow checkouts retain
  a runnable default suite. Source-process tests do not prove packaged binaries
  or a real shutdown/restart of the same application database.

- Feature-disable safety exceptions belong at domain boundaries as well as
  HTTP routes. Share live config/environment resolution, retain cancellation
  and cleanup, and reject caller-provided enablement that contradicts the live
  flag. A preview that creates signing material is a write. Keep new Looks
  legacy-format import separate from the existing wardrobe compatibility API.
  Map a disablement detected after HTTP preflight to 503 without durable writes.

- Snapshot freeze acceptance should use an actual approved/submitted shot,
  then try valid server-created look alternatives while keeping effective
  shared strings unchanged. Compare complete persisted rows after refusals
  and preserve linked history after a permitted future scoped edit. Reorder
  tests must retain the original stable-ID events and historical progression
  evidence; recomputing a new distribution would test a different contract.

- Integration acceptance must connect each look creation route to explicit
  session application, reviewed progression and persisted final prompts after
  live catalogue changes. Separate resolver and compiler tests do not prove
  that chain. Malformed-snapshot probes should recompute the content digest
  after corruption so identity validation is tested independently of digest
  mismatch. A provider-failure test must actually fail the provider; missing
  vision configuration exercises a different boundary.

- A reviewed progression must bind the exact saved plan and every effective
  wardrobe, including retained scoped events, before applying through the normal
  plan CAS. Preserve local overrides and refuse selected stages that cannot be
  represented with one event per take; never silently omit a requested stage.
  Acceptance must retain selective invalidation and generated continuity rules:
  unchanged verified ready work can copy forward, and event-only changes do not
  alter frozen initial wardrobe or generated history.

- Snapshot wording validation must use the same boundary whitespace set across
  Python and JavaScript: `str.strip()` and `String.trim()` differ for FEFF, NEL
  and four ASCII separator controls. Reject the union at the boundary while
  retaining internal bytes, and verify parity through the real JavaScript
  module. Keep historical catalogue helpers separate from strict snapshot
  derivation; a missing outfit preserves clothing rather than implying a
  garment-free state.

- Saved-look application must load and verify one immutable server version and
  share the normal plan CAS effects without weakening generic-save ownership.
  When an appearance-only snapshot replaces an outfit snapshot, a kept wardrobe
  cannot retain `saved_look` origin against the absent outfit: require explicit
  Keep, preserve its exact text and record `user` origin. Reject unrepresentable
  SQLite version identities before binding parameters; strict integer typing
  alone does not prevent overflow at the persistence boundary.

- Repository-authored code, comments, UI, and documentation are English-only
  and must not contain personal or machine-specific data.
- `AGENTS.md`, the README/docs, source code, tests, and OpenSpec artifacts are
  the project sources of truth; bootstrap documentation records only facts
  verified from them.
- Legacy sessions and the `resource-v1` session-planning path are deliberate
  compatibility boundaries. Future work must preserve their distinction and
  the no-GPU/no-network test boundary.
- The approved `simplify-resource-session-workflow` plan is implemented in task
  order. Task 1.1 is the first real dependency and remains backend-only:
  persisted browser-import selection/file/claim state, reservations, recovery,
  and cleanup. HTTP contracts, canonical import bridging, compatibility
  adapters, and UI belong to later tasks.
- The Task 1.1 architecture uses an additive selection table plus an ordered
  selection-file table, with the active commit claim stored on the selection
  row and acquired by conditional transactional state change. This is enough
  to prove single ownership without introducing a queue or generic operation
  framework early.
- Browser-import staging must remain separate from the existing path-import
  attestation files. Cleanup targets only opaque staged files, remains
  retryable after a terminal transition, and never infers or deletes committed
  resource state.
- Filesystem deletion is not transactional with SQLite. A helper called inside
  a nested `db.transaction()` cannot delete staged bytes before the outermost
  commit: a later rollback restores the database but cannot restore the file.
  Persist the terminal transition first, clean afterward, then persist the
  verified cleanup result or warning separately.
- File finalization must keep one durable path to the bytes across every crash
  boundary. Renaming before the manifest transaction commits can leave the row
  pointing at a missing old name and recovery falsely deleting only that name.
- Bounded recovery needs deterministic forward progress. Limiting an
  unfiltered candidate query can repeatedly revisit ineligible tombstones and
  starve expired claims or cleanup failures; tests must prove both the bound and
  progress. A concurrency test must execute concurrent workers rather than
  assert the same outcomes sequentially.
- Post-commit deletion is a rule for every valid staged-byte removal path, not
  only terminal cancel/commit helpers. File removal and expiry branches must
  also preserve bytes when an enclosing transaction rolls back; checking every
  `_safe_delete_file` and `_clean_selection_files` caller is the reliable
  acceptance method.
- A post-commit callback is not durable work by itself. Recovery queries must
  explicitly select the database state left between a successful commit and a
  process stopping before its callback runs. For file removal, that means an
  open selection can own a `removed` file with pending cleanup; startup,
  record-local, and opportunistic recovery must all make bounded progress on
  that state without waiting for selection expiry.
- Task 1.1 acceptance requires reproducing the callback-loss crash window, not
  only exercising the normal callback. The accepted recovery keeps the removed
  file outside the manifest, preserves revision, counters, and invalidated
  preview fields, and changes only cleanup evidence while startup, record-local,
  and bounded opportunistic paths remove the recorded staged bytes.
- Task 1.2 is an HTTP/projection boundary over Task 1.1, not the canonical
  import bridge. Upload replay must prove exact incoming-byte identity after
  response loss; matching only `upload_id` and display filename is insufficient.
  The public `SelectionView` must be an explicit whitelist that never serializes
  database rows, paths, fingerprints, claim data, cleanup internals, or
  nanosecond timestamps. Preview/commit integration, compatibility parsing, and
  frontend stale-response handling remain in Tasks 1.3, 1.4, and 1.5.
- Green route tests are not semantic proof when they encode optional values that
  OpenSpec requires. Task 1.2 review must explicitly probe omitted revisions,
  empty/extra PATCH bodies, framework-generated validation errors, concurrent
  replay ownership, finalize failures, and persisted nested private/unsafe
  values. A whitelist of top-level `SelectionView` keys is insufficient if
  nested preview or commit dictionaries are passed through unchanged.
- Framework type coercion and multipart parameter binding are part of the HTTP
  trust boundary. A typed `int` model can turn JSON booleans, strings, or
  integral floats into a revision before a domain validator sees them, while a
  single `UploadFile`/`Form` signature can silently select one duplicate part.
  Acceptance must probe raw HTTP shapes and zero-mutation outcomes, not only
  call the post-binding model or domain helper.
- A denylist of private-looking key names is not a canonical projection.
  Unknown keys and path values under innocuous names still escape. Preview and
  commit results need explicit shape-aware allowlists plus persisted sentinel
  tests for both branches.
- A safe projection must preserve the repository's actual authoritative
  canonical report shape. A second test-shaped schema can both discard real
  fields and reasons and add speculative fields, even when its top-level
  allowlist looks restrictive.
- Persisted preview evidence must be validated, not coerced: preview tokens are
  opaque strings, manifest digests are lowercase hexadecimal strings, and
  committability is boolean. Invalid stored evidence fails closed rather than
  becoming a plausible public value.
- Equivalent transport forms belong to one trust boundary. Media types require
  semantic case-insensitive parsing, and every revision transport must reject
  booleans, floats, and strings before framework coercion changes their type.
- Client filenames, invalid identifiers, and multipart field names are
  untrusted display and error inputs. Public filenames must be display-only,
  and stable errors must not echo path-like client data.
- A synthesized public view after an authoritative lookup fails can conceal an
  ownership or transaction-visibility defect. Idempotent replay must return the
  persisted authoritative result or fail explicitly; a fallback response is
  not proof of the invariant.
- Task 1.2 repair 3 must use transport-specific decoding into shared canonical
  values: JSON revisions retain their original type, query revisions use an
  explicit decimal grammar, and both meet one safe-integer range invariant.
- Canonical report safety belongs beside `resource_service.safe_report`.
  SelectionView may validate and copy that exact shape, but must not maintain a
  second legacy/speculative projection or partially repair malformed evidence.
- Corrupt persisted public evidence is a server-integrity failure. Return one
  fixed path-free error without a fabricated current view; never turn invalid
  storage into zeros, strings, booleans, empty lists, or partial reports.
- A validator placed beside a canonical producer is not automatically the same
  contract. It must accept every genuine producer output and reject impossible
  enum, digest, count and phase combinations; otherwise it is still a second
  hand-maintained schema with a new location.
- Validate target values before their CAS transaction. Rejecting them only when
  serializing the response can commit invalid data and a revision bump, then
  return `500`, violating both stable `422` behavior and zero-mutation safety.
- Fail-closed state validation includes relationships, not only scalar types:
  committed state requires its atomic commit result, and an empty serialized
  result is malformed evidence rather than an absent nullable value.
- A durable idempotency decision is incomplete if the HTTP response performs a
  second mutable recovery read. Create/replay now projects its authoritative
  view while the durable decision remains serialized, so concurrent equivalent
  requests converge through one response contract.
- Compatibility wrappers must fail closed after durable state disappears. A
  previously canonical view is still stale evidence after an authoritative
  reload returns no row and must never become a success fallback.
- Task 1.2 aggregate acceptance requires both semantic probes and sustained
  post-load concurrency. Thirty synchronized five-request batches passed after
  the focused suites before the task was marked complete.
- Task 1.3 browser attestations must bind the complete canonical preview,
  selection identity, revision, manifest digest, and effective targets. Browser
  commits therefore use a SQLite claim rather than consuming the legacy
  filesystem `.claimed` marker; path imports retain that marker's one-shot
  semantics.
- Accepted resources, derived coverage, and the selection `commit_result` must
  remain inside one outer SQLite transaction. Crashes before durable commit
  leave zero partial rows and a lease-recoverable selection, while crashes after
  commit replay the stored result without re-import.
- Response loss is a durable-state case, not a new import request. Replay must
  return the authoritative stored result, preserve accounting and revision
  identity, and leave cleanup as retryable post-commit work that cannot remove
  committed resources.
- Task 1.3 acceptance required adversarial fingerprint/attestation mutation,
  ownership-loss, exception-sanitization, atomicity, concurrency, crash-window,
  cleanup, and legacy compatibility probes in addition to the repository gates.
- Browser compatibility is an adapter boundary: collection-only `items`
  envelopes are relaxed only in browser mode, while legacy parser
  classification and path/API/CLI preview serialization remain unchanged.
- An auxiliary choice is valid only when it matches candidates recalculated from
  fingerprint-verified staged bytes. An allowlisted kind is not sufficient;
  empty, out-of-set, or changed choices must fail closed before resource writes.
- Browser-only preview metadata belongs in the browser attestation body and
  must not be added to the legacy serialized preview contract.
- Task 1.5 acceptance uses two separate ordering authorities: `selection_revision`
  decides ordering within one active selection, while an epoch rejects responses
  from a superseded selection. A request that started earlier can still win when
  it returns the higher server revision.
- The browser must reconstruct the closed SelectionView allowlist before storing
  it in React state. Import requires the complete current preview tuple, and HTTP
  202 remains visibly committing until status returns the durable committed view.
- Task 1.6 is formally closed at 6 of 72 tasks after independent backend and
  real frontend contract acceptance. Its integration gate covers stale and
  terminal selection states, duplicate accounting, crash recovery, cancel/commit
  races, safe public response shapes, and an actual payload-free library-list
  fixture. At that checkpoint, Task 2.1 was the next pending task.
- The final SafeCommitReport boundary is structural in the frontend: exact public
  keys, JSON types, nullability, arrays/objects, JavaScript-safe integers, and
  explicit allowlisted reconstruction. Buckets, kinds, classifications,
  identifier vocabulary, library naming, importer accounting, and digest
  relationships remain backend semantics. A present invalid `preview.report`
  rejects the complete SelectionView; there is no canonical-to-legacy fallback.
- A superseded browser attestation may remain as a physical orphan without
  authority. The durable selection row determines the usable preview, TTL is a
  logical expiry boundary, terminal cleanup removes the authoritative token,
  and Task 1.6 introduces no global filesystem sweep.
- Task 2.1 is formally closed after independent acceptance. The reusable opt-in
  `RequestLimitRoute` applies the authoritative 10 MiB actual-streamed-body
  limit before JSON/Pydantic or multipart parsing and writes, including missing
  or false Content-Length. Pre-read replay never performs a second network
  read; incomplete disconnects stop before downstream work, while legacy
  endpoints remain unaffected. The closure adds 27 tests and brings the
  reproducible backend collection to 1,924 tests.
- Task 2.2 is formally closed after independent acceptance. The shared
  `backend.enhance` transport adds field-preserving `run_structured(...)` while
  keeping historical `run(...)`, `clean`, `clean_fields`, and callers intact.
  Structured output preserves fields, values, types, nested arrays, and provider
  order, requires a JSON object root, and rejects duplicate keys. URL, auth,
  timeout, and reasoning fallback are shared; structured retry preserves
  `response_format`. Error sanitization excludes `llm_key`, Authorization, URL
  credentials/query secrets, provider bodies, and exception strings. The 25 new
  tests bring the reproducible collection to 1,949. Future consumers remain
  out of scope; Task 2.3 is next.
- Task 2.3 is formally closed after independent acceptance. The authority
  matrix blocks public raw begin/complete for every plan with authoring
  metadata, blocks automatic direct and bulk preparation, and closes the
  direct Python finalizer bypass before persistence or assistant work.
  Automatic readiness is reserved for the future fenced `prepare_takes`
  operation. Validated manual preparation, historical pre-authoring expert
  preparation, and legacy composition remain compatible. Malformed authoring
  fails closed, `schema_version` accepts only integer `1`, and bulk preflight
  prevents partial mutation. The closure adds 22 authority tests and the
  reproducible collection is 1,971 tests; Task 2.4 is next.
- Task 2.4 is formally closed after independent acceptance. Authoring evidence
  is derived server-side, manual preparation persists only an internally sealed
  result, and raw `complete_preparation` remains restricted to pre-authoring
  plans. Automatic preparation remains blocked until the future fenced
  operation. The read-only validator rejects malformed, non-object, strict-type,
  and closed-shape evidence; Review, Recovery, Approve, and Submit fail closed,
  with sanitized HTTP diagnostics and zero-write rejection paths. The closure
  was verified against 2,046 collected tests; Task 2.5 remains pending.
- Task 2.5 is formally closed after independent acceptance. The offensive A-L
  matrix covers forged final prompts, effective state and take choices,
  assistant output/provenance/request evidence and digests, automatic
  `manual_completion` rejection, locked/shared/resource-derived overrides, raw
  begin/complete compatibility, and pre-authoring expert completion. Arbitrary
  historical provenance remains compatible only for plans without authoring
  metadata. No product code changed; the group 2 closure was verified against
  2,049 tests. Task 3.1 is next.
- Task 3.1 is formally closed after independent acceptance. Selected
  translation-map content is resolved server-side by `selection_id`, `file_id`,
  and `expected_revision`; the staged file is the exclusive byte authority and
  one file handle materializes `raw_bytes` for size, mtime, SHA-256, fingerprint,
  candidate inspection, UTF-8, and JSON checks. This removes the TOCTOU window.
  Preview delegates to `preview_translation_map()`, apply delegates to
  `apply_translation_map()`, and `apply_revision_translation()` is not used.
  The historical bulk validator remains the semantic authority, preserving
  authorization, canonical digest, attestation, and library-fingerprint
  checks. Both routes use the real 10 MiB `RequestLimitRoute` boundary;
  missing/false `Content-Length` is rejected with 413 before parsing/writes,
  including exact-boundary and plus-one tests. Invalid selected maps fail
  through sanitized controlled errors. The verified collection is 2,063 tests;
  Task 3.2 was next.
- Task 3.2 is formally closed after independent acceptance. `GET
  /api/resources/libraries/{library_key}/translations/rows` exposes a safe
  source-backed projection without raw payloads, paths, or internal
  fingerprints. `buildTranslationMapFromRows(rows)` creates a direct
  `translation_map` while preserving scalar/list contracts and keeping list
  items as independent scalar entries. Required already-English strings get
  explicit identity translations; optional English strings do not. Compatible
  duplicate sources merge deterministically, while incompatible translation or
  shape duplicates produce explicit diagnostics; there is no last-write-wins.
  Valid sidecars are preserved. Corrupt sidecars are diagnosed and do not
  produce editable rows, and public diagnostics are sanitized.
- Task 3.2 manual Preview uses canonical bulk `/translations/preview` and
  manual Apply uses canonical bulk `/translations/apply`. Attestation, map
  digest, and library fingerprint remain authoritative. The
  `apply_revision_translation` path and single-revision endpoint are not used.
  Editing, reload, or Apply errors invalidate preview/token authorization, and
  late responses cannot reactivate stale authorization. Task 3.1's selected-map
  flow and `map_path`/direct-map compatibility remain intact. The accepted
  closure was verified against 2,072 backend tests and 362 frontend tests;
  Task 3.3 is next.
- Task 3.3 is formally closed after independent acceptance. Optional proposals
  use `POST /api/resources/libraries/{library_key}/translations/proposals` and
  accept at most twenty identity-only source entries. Scalar values and list
  items are separate entries. The identity is `source_id`,
  `content_digest`, canonical `field`, `source_shape`, and `list_index`; source
  text and eligibility are resolved server-side from the canonical projection.
  Only pending, authorized `ROLE_DESCRIPTIVE_INPUT` rows are eligible, existing
  translations are not implicitly overwritten, and `identity_required` rows do
  not consume the assistant.
- The proposal transport reuses `backend.enhance.run_structured(...)` and keeps
  provider keys (`entry-0` through `entry-N`), canonical/list order, and
  repeated-source identities server-owned. Strict input validation rejects
  unsolicited fields and coercion of `list_index`; schema, stale, and
  ineligible errors are sanitized. Provider output must be exactly the
  expected entry keys mapped to English strings; extra, missing, malformed, or
  non-English output rejects the entire proposal.
- Proposals are write-free until the existing reviewed flow reaches explicit
  Preview and explicit Apply: no sidecar, attestation, implicit Preview/Apply,
  or direct revision shortcut occurs at generation. Manual edits, row reloads,
  global/cross-library reloads, and a second Suggest fence stale responses;
  global reload clears `proposalBusy`. The feature flag reuses
  `is_resource_planning_enabled()` and returns HTTP 503 before body/schema,
  source, or provider processing when disabled; `run_structured` is not called.
  Tasks 3.1 and 3.2 remain compatible, and Task 3.4 was next.
- Task 3.4 is formally closed after independent acceptance. The Resource
  Browser separates Imported from Needs translation, Ready, and Needs source
  correction, with direct Create session, Translate, and Inspect source/
  Re-import actions. Apply and import force readiness refresh. Safe readiness
  projection omits raw payloads and arbitrary coverage/translation markers;
  invalid persisted sidecars remain pending and inspectable. Imported identity
  is authoritative only from `commit_result.files[].accepted` and the complete
  `(library_key, source_id, content_digest)` tuple.
- Proposal, manual-preview, and map-preview fencing rejects stale responses.
  `mapPath` remains editable during Preview and Apply; `mapOperation` permits
  a real A-to-B edit and a new Preview while A is pending, ignores late A,
  preserves B authorization, keeps Apply in flight, and blocks incompatible
  actions. Apply success still requires the readiness refresh. The closure was
  verified with 416 frontend tests, 79 focused resource-service tests, 10
  privacy tests, 36 shoot tests, a successful build, strict OpenSpec
  validation, and clean diff checks. Task 3.5 was pending at that checkpoint.
- Task 3.5 is formally closed after independent acceptance. This test-only
  closure verifies manual source-backed translation without a map or assistant,
  distinguishes missing translation from invalid source, diagnoses invalid
  sidecars, and proves provider failure recovery through valid manual Preview
  and explicit Apply. Malformed provider output is rejected as a whole;
  unauthorized, stale, and ineligible proposals are rejected before the
  provider, with the 20/21 bound and complete independent revision snapshots.
  Compatible duplicate sources merge deterministically while conflicting
  duplicates block preview. Existing stale attestation/library and selected-map
  coverage checks remain intact. Real HTTP bodies above 10 MiB, including
  missing or false `Content-Length`, fail before parsing/writes. The workflow
  remains write-free until Apply and performs no automatic Apply, session, or
  generation. No product defect was found. Group 3, Actionable translation
  readiness, is complete; at that checkpoint Task 4.1 remained pending and
  had not started.
- Task 4.1 is formally closed after independent acceptance. The closed
  authoring-v1 validator enforces exact shapes and policy unions, while generic
  saves echo server-owned blocks and reconcile changed shared-state metadata
  against the current CAS winner without discarding historical evidence.
  Frontend normalization and payload construction preserve authoring, empty
  take arrays, and missing or invalid IDs without fabricating replacements. A
  synchronized concurrent-save regression proves one CAS winner and atomic
  persisted state. The verified gates include 2,153 backend tests, 426
  frontend tests, focused session-plan/preparation-authority/resource-
  preparation tests, privacy and shoot checks, frontend build, strict OpenSpec
  validation, and clean diff checks. Task 4.2 is next and remains unstarted.
- Task 4.2 is formally closed after independent acceptance. Reusable strict
  count validation accepts integer authoring counts 1–500 and rejects bool,
  floats, numeric strings, and invalid values without coercion; brief validation
  is shared and capped at 2,000 characters. Apply the 500 ceiling only when an
  authoring plan grows, using the current persisted plan inside the winning CAS.
  Existing authoring plans above 500 may remain or shrink but cannot grow;
  expert/pre-authoring and legacy behavior stays uncapped, and twenty is not a
  plan limit. The `10 ** 5000` regression protects against exception-message
  formatting raising `ValueError`. The 2,172-test backend suite, focused plan
  tests, privacy/shoot checks, strict OpenSpec validation, and diff checks
  passed. Task 4.3 is next.
- Task 4.3 is formally closed after independent acceptance. Resolve the primary
  workflow server-side from Advanced override then model default; validate the
  existing primary/reference compatibility rules and persist a server-owned
  four-field binding (`workflow_id`, `kind`, `graph_digest`, `node_map_digest`).
  Validate drift at preparation, approval, and submission, including inside
  write transactions. The binding survives later model-default changes;
  changing the primary workflow requires a new authoring session, while
  `reference_workflow_id` stays separate. Preserve pre-authoring and legacy
  behavior. Task 4.4 is pending.
- Task 4.4 guided creation passed independent acceptance and is formally
  closed. Normalize all server defaults before hashing the
  request body, exclude `request_id` from that digest, and store the exact
  success response rather than reconstructing it from mutable session state.
  Persist the idempotency record, session, initial plan, stable take IDs, and
  response in one `BEGIN IMMEDIATE` transaction so response loss, concurrent
  retries, and injected failures cannot create duplicates or orphans.
- A new creation path must preserve established plan semantics, not only schema
  validity. The guided initial plan therefore uses
  `detect_resource_constant_conflicts` before persistence; an unconditional
  empty conflict list hid real look/resource conflicts even though the plan was
  otherwise valid.
- Intermittent failures in two existing concurrent session-plan tests were not
  causally attributable to Task 4.4. Targeted order/stress runs passed and the
  final 2,256-test suite was green. Do not broaden a bounded feature task into a
  shared SQLite concurrency repair without a reproducible mechanism.
- Task 4.5 keeps one effective projection boundary for session detail, list,
  and search: resource-v1 reads validated plan constants, while legacy sessions
  continue reading their row columns. Search must filter the projected values,
  not stale storage columns.
- A resource-v1 session without a readable plan is inconsistent state, not a
  compatibility fallback. Public rows expose a stable diagnostic and null
  effective constants so stale legacy text cannot leak into display or search.
- The generic session PATCH accepts `look` only to detect and reject resource-v1
  attempts with `plan_field_required`; it does not add legacy look mutation.
  Resource-v1 look and wardrobe remain plan-CAS owned.
- Task 4.6 shared summaries reuse the exact selected-revision loader and
  authorized descriptive-input resolver used by preparation. Keep source
  descriptions independent of empty additional constraints, project effective
  values separately from origin metadata, and return fixed diagnostic codes
  instead of raw resource errors when a scene cannot be authorized.
- Task 4.7 checks generated continuity inside the winning plan CAS. Compare
  the full saved-look snapshot as canonical JSON: its content digest alone
  omits logical identity and version, while array order and aside wording are
  significant. Keep the existing constant-change test separate so this freeze
  does not introduce Task 7.3 automatic invalidation. A submitted shot is
  pending while its linked prepared take is already generated, so the freeze
  begins at queueing; scoped wardrobe events remain editable without rewriting
  generated evidence.
- Task 4.8 found that closed policy-shape validation did not compare fixed
  values with explicit take choices. Check that conflict inside the winning plan
  CAS after the generated-continuity guard and before writes, so conflicting
  drafts fail without a revision while existing continuity refusals retain
  precedence. API tests should assert the real response shape and persisted
  state, not only the validator result.
- Task 5.1 stores authoring-operation identity and ordered progress in an
  additive table. A partial unique index excludes concurrent active and
  cancel-requested operations across kinds; terminal rows release the claim
  but retain their request IDs and evidence. A SQL trigger must also prevent
  identity and original-request rewrites: insertion uniqueness alone let a
  terminal row change its request ID and allowed the old ID to be reused.
  Resume may still advance state, fencing, lease, and progress on that row.
- Task 5.2 starts and replays claims inside one transaction and keeps status
  read-only. Shared suggestions select unresolved origins, not false-like
  effective strings: an empty value with `origin=user` is a completed choice.
  A disabled start returns 503 even for an identical replay; GET status remains
  available. OperationView does not expose request digests or fencing state.
  Execution, lease renewal, and recovery remain separate later tasks.
- Task 5.3 binds each renewed lease to a signed snapshot of effective operation
  inputs. Rechecking only the start-request digest and current validity missed
  a valid translation edit under the same resource content digest and plan
  revision. Both operation kinds now compare the renewed input fingerprint
  inside the fenced response transaction; a copied ticket with edited fields
  fails signature validation. Result and ordered progress commit together.
  Actual assistant workers and prepared-take snapshots remain later tasks.
- Task 5.4 recovery preserves completed operation results while expiring prior
  owners, finalizing cancellation, and incrementing fencing on resume. A
  durable input digest is needed in addition to plan revision: authorized
  translations can change without changing that revision or resource content
  digest. Older rows without that digest must reject resume instead of
  reconstructing unprovable authority from current inputs. Recheck the live
  feature flag inside renewal and response write transactions and commit
  cancellation before returning a refusal. Real assistant workers and the
  prepared-take snapshot bridge remain in later tasks.
- Task 5.5 stores reviewed shared-suggestion acceptance and its replay receipt
  in the same transaction as plan CAS. Persist exact proposal input/output and
  edited values with per-field origin; pending proposals do not change the plan.
  Keep assistant request parameters on an allowlist of non-secret transport
  controls before saving or accepting evidence, so credentials cannot enter
  the plan or acceptance response. Replays use the stored result and create no
  second revision. The real suggestion worker remains Task 6.3.
- Task 5.6 tests the existing operation protocol at its persistence boundary:
  simultaneous starts of different kinds share one session claim; a request ID
  is unique within a session but reusable in another; a resumed claim fences
  late output from its previous owner; and startup recovery preserves committed
  progress after reopening SQLite. The real assistant workers belong to later
  tasks, so these tests do not claim remote-call or take-snapshot coverage.
- Task 6.1 keeps simple guided scene authority at the existing exact ready-room
  boundary. A ready fused revision remains usable through the pre-authoring
  expert draft path; its selected revision triple and complete authorized prose
  are not decomposed into automatic fields. The Resources UI makes that route
  explicit and offers a room filter as the structured-scene alternative. Do not
  narrow the generic expert plan validator to enforce guided-only rules.
- Task 6.2 binds adaptations to the exact translation-aware descriptive value
  consumed by preparation. Recheck `source_value` at the shared applicability
  boundary and preserve obsolete approvals as history; the same resource triple
  can have a changed sidecar. The expert raw `begin`/`complete` path needs the
  same stale-approval guard before `ready`, even when structural conflict checks
  find no contradiction. Review shows complete authorized fused prose and the
  separate approved adaptation without claiming semantic conflict detection.
- Task 6.3 runs missing shared-choice suggestions through the existing fenced
  operation and records the actual non-secret assistant request. Proposals remain
  outside the plan until reviewed CAS acceptance; explicit empty/manual choices
  are authoritative. Bind every prompt input to the operation fingerprint:
  model `trigger` and `base_positive` drifted during an in-flight call until
  they were included, with lease renewal before prompt construction. Keep the
  take worker and browser controls in their separately assigned tasks.
- Task 6.4 couples each automatic ready snapshot to the operation progress
  write inside one fenced transaction. Read-only evidence validation must bind
  the exact assistant request as well as its output to that committed result;
  checking only the request shape let altered model provenance pass review.
  Reject an internal `prepare_takes` result without its ready snapshot. Keep
  duplicate detection with its separately assigned task.
- Task 6.5 verifies the real automatic operation boundary with invalid output
  and terminal replay, rather than relying only on the pure field validator.
  A fused scene can contradict camera, pose or location despite structurally
  valid output; show its complete text and prompt for explicit semantic review.
- Task 7.1 records exact bounded writer context and predecessor references for
  automatic takes, including fixed takes without an assistant call. Validate
  finalized predecessors before trusting their summaries; an invalid ancestor
  must block descendant recovery and approval. Compare persisted JSON evidence
  with type-sensitive equality because Python equates booleans and integers.
  Keep the full-plan operation digest for fencing; creative context excludes
  the total count.
- Task 7.2 reuses current ready/generated snapshots before another assistant
  call and records that reuse with the operation progress under the same fence.
  Validate saved authoring evidence inside the persistence transaction as well
  as before scheduling; a changed snapshot must not become completed progress.
  Continue a larger plan with another bounded operation, preserving prior
  snapshots and their original operation provenance.
- Task 7.3 computes automatic downstream invalidation from the first changed
  take position, including removal and reorder, because ordinal and predecessor
  context bind later drafts. Total count alone does not change earlier creative
  inputs. Keep manual invalidation based on direct inputs and wardrobe, and
  preserve generated rows and assistant provenance across mode changes. Task 7.5
  copies eligible earlier ready rows into the current revision.
- Task 7.4 hashes sorted resource triples with each authorized descriptive
  field and list in resolver order, plus exact reviewed adaptations. Revalidate
  unlinked ready rows against current inputs; unused sidecar metadata does not
  change the digest. Never backfill missing historical evidence. Expert raw
  prompts stay caller-owned, so their declared adaptations must match persisted
  approvals exactly; the server cannot prove semantic use inside arbitrary text.
- Task 7.5 validates source and destination snapshots inside plan CAS before
  retaining an unchanged ready prompt. Its copy lineage keeps the original
  assistant operation and predecessor identity while binding the new revision;
  current copies still require explicit approval. Task 7.6 now carries only
  consumed, verified adaptations into the destination revision. Changed
  translations, corrupt evidence, linked history and conflicting destinations
  cannot become current ready copies.
- Task 7.6 keeps adaptation loaders scoped to the exact revision. Copy-forward
  writes new authorization rows in the plan CAS only after checking consumed
  source rows and destination applicability; lineage binds both row IDs and
  a canonical digest of the resource field and exact reviewed values. Reuse
  identical destination rows, reject conflicts atomically, and leave missing
  or stale approvals for fresh review. Tests must cover both new insertion and
  identical-row reuse, then recover, approve and submit the current copy.
- Task 7.7 derives approval effectiveness from current workflow and resource
  inputs, rather than trusting the stored review revision. Validate every
  unlinked ready snapshot within approval and submission transactions, including
  pre-authoring expert evidence. An idempotent retry of linked history returns
  its existing shot without revalidating mutable dependencies. A selected batch
  must roll back all shot and link writes if one member becomes stale.
- Task 7.8 diagnoses current resource consumption before creating a dependency
  revision. No-drift refresh leaves approval, operation ownership, timestamps
  and preparation rows unchanged. Verify copy sources before advancing CAS,
  compare only consumed adaptations, and protect linked take IDs across all
  revisions. Resource evidence must use the persisted plan kind's namespace;
  a structurally valid foreign block cannot replace missing original evidence.
- Task 7.9 groups duplicate comparisons by verified copy lineage, not matching
  text. Preserve distinct genuine generated origins and freeze representative
  identities and choice digests at finalization so future rows do not rewrite
  the review evidence. A newly flagged automatic snapshot must revoke earlier
  approval in the same transaction; explicit later approval permits deliberate
  repetition, and identical reuse must retain that approval and existing links.
- Task 7.10 acceptance distinguishes existing pre-authoring coverage from the
  authoring-v1 operation pipeline. Translation/submission races must use the
  canonical translation write boundary and synchronized competing actors;
  linked-history checks need a real persisted shot, not only a generated marker.
- Copy-forward destination conflicts must use the existing HTTP conflict mapper
  in both plan save and resource refresh; transaction rollback alone left these
  failures exposed as server errors.
- Recovery without scheduling work cannot prove historical takes are protected
  from automatic reauthoring. Task 7.10 reproduced a real linked take becoming
  ready again after CAS. Reject earlier-revision submitted stable IDs in the
  shared operation context, before claim creation or lease/response validation;
  retain current-revision snapshot reuse and terminal request replay.
- Task 8.1 uses the existing atomic guided boundary for its initial room form:
  a generic plan save cannot create the server-owned workflow binding. Use the
  backend's `llm_ok` signal for the initial mode, preserve exact scene identity,
  and freeze creation inputs while a request is pending. An unknown creation
  outcome must not expose a fresh submission; full retry UX remains Task 8.3.
  Independent probes also require late creation responses to respect component
  unmount and every expert entry button to honor the same active-form exclusion.
- Task 8.2 keeps explicit empty choices in the existing plan CAS through a
  strict intent list, without accepting invented origin metadata. Pending
  shared writes must protect edits, and each asynchronous continuation must
  check the live session epoch. Readback after response loss must confirm both
  effective value and origin before reporting success; independent interleaving
  probes caught edit loss, a cross-session notice and a false empty-choice notice.
- Task 8.3 retries unknown guided creation with its frozen request body and
  UUID, independent of refreshed scene/model inventory. A malformed error body
  does not prove rejection even when its HTTP status is 422; keep the attempt
  unknown until a valid stored result or stable domain refusal arrives. Preserve
  status through an opt-in API method without changing other callers, guard
  duplicate sends synchronously, and keep the pre-authoring expert path separate.
- Task 8.4 keeps one operation panel across both authoring kinds. Browser
  storage holds recovery hints only; server GETs own progress and eligibility.
  Unknown starts must retain the frozen request even when a 5xx body looks
  stable; independent real-transport probes caught that body validation alone
  discarded the UUID. Only a stable 4xx refusal resolves a rejected start.
  Resume keeps the operation ID, so terminal plan/review refresh must reset
  across resumed ownership. Selection cleanup warnings remain outside the
  closed OperationView and use the existing lazy-recovery GET action.
- Task 8.5 review distinguishes plan-owned session constants from saved take
  choices. Preserve explicit empty snapshot values instead of substituting a
  current draft. A stable take ID linked in any prior revision remains submitted
  history even when recovery lists its current revision as missing; downstream
  warnings and preparation targets must protect that history together.
- Backend response fixtures need a reproducible producer and a drift check;
  hand-authored component mocks alone cannot prove the HTTP contract. Manual
  batch preparation returns a `prepared` snapshot array, so a UI count must
  derive from that array rather than an invented `completed_count` field.
- Reproducible browser acceptance can use the backend's existing static mount
  with a fresh frontend build and isolated fake assistant. Keep observed HTTP
  status/body and rendered labels in the guide; close SQLite before removing
  temporary demo data on Windows, and verify both cleanup and listener shutdown.
- Saved-look history stores complete ordered garment definitions and validates
  the appearance/outfit digest without live catalogue reads. Reuse verified
  historical definitions when appending a version; changed garment wording
  gets a new key, and a name-only edit can retain its content digest.
- A successful mutation must fence earlier list reads before merging its result.
  Independent Refresh/Save probes caught a late list erasing a new look and
  downgrading version history; both cases now have retained component tests.
- Portable look equality covers the complete validated envelope, including
  logical identity, display name and untrusted origin annotation. Keep that
  digest separate from the appearance/outfit snapshot digest; normalize garment
  definitions by the declared reference order before hashing.
- A closed export projects only immutable saved definitions, never live
  catalogue or private evidence. A path-based endpoint must support every key
  allowed by its schema: independent tests caught a legal slash-containing look
  key being rejected by the new export route before acceptance.
- Portable imports retain a unique original-identity/pre-remap-digest receipt
  alongside their immutable destination and exact local mappings. Validate that
  destination before replay; export equality and receipt equality are separate
  no-op paths. Portable origin annotations never become trusted local evidence.
- Every import replay shortcut must honor the reviewed destination, including
  local equality after a store change. Keep portable schema validation separate
  from SQLite storage limits; refusing an unrepresentable next version must
  preserve the valid save-copy option. Independent regressions caught both
  overflow and a destination substitution before Task 9.3 acceptance.
- Legacy garment/outfit imports have no look identity. Keep their canonical
  input receipt separate from portable look receipts and create a named look
  only through an explicit later action. Receipt replay must verify complete
  destination definitions, including catalogue-only references and labels;
  changes require diagnosis rather than allocating replacement records.
- Prove atomic import rollback at the last receipt write, not only through
  invalid preflight input. Distinct preview token purposes prevent one import
  format from authorizing the other; unrepresentable garment keys require
  reviewed remapping before comma-separated outfit storage.
- Pillow decode alone accepts trailing payloads. Photo staging also verifies
  exact container termination and PNG CRCs; valid embedded metadata remains
  supported without claiming universal detection of hidden payloads.
- Persist photo ownership before writing either temporary or published bytes.
  A post-rename process-loss probe exposed files invisible to row-based expiry;
  durable publishing state and deterministic owned names make recovery possible.
- Bounded cleanup needs forward progress despite persistent locks. Rotate
  eligible rows and treat missing owned files individually so a disappearing
  temporary file cannot hide a remaining published image.
- Concurrent HTTP probes use one test client per thread. Sharing one client
  produced a harness SQLite failure; preserve assertions when repairing the
  harness, and rerun the complete suite before acceptance.
- Check the staged diff before committing new files. An unstaged diff omits
  untracked additions and did not expose surplus blank lines at their EOF.
- Shared image capability must require an explicit vision model before opening
  HTTP, even when the text model itself supports images. Discovery can record
  that same ID explicitly; an operator declaration is distinct from detected
  capability. Fence late discovery when endpoint or model choices change.
- Stable visual failure mapping must cover output parsing and empty cleaned
  results as well as provider rejection. Keep text errors compatible and do
  not claim staged-photo extraction integration from independent lifecycle
  retention tests; that connection belongs to the proposal task.
- Photo proposals need separate transient ownership and durable version evidence:
  stage cleanup and tombstone purge must never remove the saved textual request,
  validated output, source metadata or exact reviewed corrections. Replace image
  request parts with verified metadata from the same bytes actually submitted;
  retain final request parameters after provider fallback, not endpoint or
  authentication configuration.
- A cleaned photo cannot be reopened to authorize an identical save retry. Check
  the durable receipt first, while preserving changed-content conflicts and
  atomic look/evidence/receipt persistence. Manual saving remains available after
  extraction failure but cannot bypass review of a published proposal.
- Failed newer extraction attempts still fence older in-flight responses. Keep
  a monotonic start authority until stage termination instead of deriving it
  from only surviving successful attempts. Photo recovery readback also needs
  the database lock when it races a save; cleanup remains post-commit work.

## Task 9.11 UI Boundary Lessons

- Portable look versions span the SQLite integer range. Keep their exact decimal
  identity at the browser boundary, bound history controls, export raw response
  bytes, and serialize declared version fields as JSON integers. A save at the
  last JavaScript-safe version may return an unsafe successor; decode every
  version-producing edit losslessly, not only unsafe inputs.
- Standard response fixtures need `text()` when testing lossless parsing. Keep
  production transport independent of mock detection and preserve assertions
  when extending the test double's response interface.
- Distinguish verified pre-write refusals from unknown write outcomes. A known
  disabled-feature refusal must display its remedy and release the action lock;
  an ambiguous failure retains authoritative readback without automatic replay.

## Guided Canvas and Wardrobe Coverage, 2026-10-07

- Controlled render probes showed explicit positive coverage descriptions
  improved garment-state adherence; a generic sentence and CFG=1 negative
  exclusions did not. Prompt text still cannot guarantee a visual result.
- A portrait canvas improved full-feet framing in direct probes, but live UI
  renders still varied. Keep canvas dimensions session-scoped and review images.
- Preserve saved-look progression as garment authority. Optional per-take
  coverage supplements it once in text-to-image and guide prompts; reference
  edits remain bare instructions.
- Live UI session 426 generated five stages at 768×1360. Guide session 427
  used its own 928×1664 workflow dimensions and generated one reference-guided
  image. Frozen and queued prompts matched in session 426.

## Task 10.3 Automatic Plan Save Boundary

- UI display defaults must not become persisted automatic choices. Normalizing
  missing camera/framing/pose/expression fields to empty strings made a one-take
  edit change every backend signature and invalidate earlier prepared takes.
  Compare the actual frontend save payload with persisted preparation evidence;
  a direct API test using an untouched sparse plan does not cover this boundary.
- Keep the conservative backend signature and copy validation. Correct the
  automatic serialization boundary rather than accepting invalid empty choices
  or weakening the preparation and review gates.

## Full Auto Task 7.6 Scenario Acceptance

An exhaustive scenario inventory is a completeness check, not proof of each
assertion. Independent review must bind evidence to the actual boundary: creation
alone does not prove execution, a component does not prove backend durability,
and a fake API journey does not prove a rendered browser. Preserve duplicate
titles with their capability and parent requirement. The corrected report covers
all 223 delta scenarios and retains explicit manual controls and ownership gates.

Distinguish contract disposition from pixel fidelity: reporting cropped output
without a compliance claim or hidden reroll can satisfy the reporting contract
while image framing remains visibly wrong. Keep accepted historical browser/live
evidence separate from current isolated gates. Disposable historical-source
startup is rollback evidence, not a live or in-place downgrade. Only Task 7.6 is
newly accepted; all 41 tasks are complete, with no automatic archive or push.
