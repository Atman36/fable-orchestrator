# Changelog

## Unreleased

- Align Orca coordination with the installed version-matched guides: continue
  owned workers through `send`, separate Task settlement from acceptance, and
  let native auto-close run without manual retention for review.
- Schedule disjoint edits in parallel with exclusive shared-check stages,
  task-owned diff attribution and one Git integration owner.
- Keep native Orca task state authoritative instead of mirroring PLAN status;
  preserve owner model/workspace settings and require explicit Board setup.
- Compare proposed behavioral rules with the current skill on independent
  cases during feedback consolidation. Require a reproducible improvement
  without regressions for new or revised rules. Obsolete guidance can still
  be removed when all required checks stay green.
- Point session startup and close to the same feedback procedure and correct
  stale references to the pipeline's evidence and specification rules.
- Reconcile Orca launch identity, permission overrides and notification
  recovery, per-tab Codex servers, and OMP fresh-session configuration and
  context renewal. Verify version-dependent behavior on the actual host.
- Reject invalid named-file inputs across the read-only validators while
  preserving explicit stdin use. Test that pipes cannot hang these checks
  and isolate Git fixtures and import outputs.
- Use a short launch card for the first non-trivial dispatch status, with one
  canonical definition and no additional approval or routing tier.
- Allow already-authorized project CI and independent diff review to overlap
  on one frozen SHA, with joint acceptance and all existing gates preserved.
- Define `no_work` as a persisted loop-round outcome with stable input identity
  and explicit wake conditions, preserving blocked and permission outcomes.
- Add optional read-only proposal validation before coordinator-owned state
  transitions, including artifact integrity and idempotent replay checks;
  existing backends and the single authoritative state remain in control.
- Add isolated recovery regressions for lost confirmations, duplicate and
  stale proposals, mismatched attempts, and missing or changed artifacts.
- Clarify how a multi-installation feedback review handles copies, archives,
  uncertain provenance, and invalid journals without editing them.
- Distinguish an authorized scratch write check from measured build capacity.
- Make the noninteractive Codex examples follow the existing stdin rule.

Merged the separate acceptance-evidence tool from the dot branch (originally
labelled 2.59.0 there), preserving the newer main/feature safeguards. Hard rules
1–5 and authorization tiers remain unchanged. On 2026-12-30 the owner explicitly
approved preserving a selected successor head model, including Codex/Astra;
this replaces the former OMP/Opus-only successor policy. No feedback records
are dispositioned by this merge.

- `scripts/check-acceptance.py` compares explicitly required gates with typed
  receipts, exact candidate SHA/ref, target and suite, and hashed artifacts.
  Component or mocked evidence cannot satisfy a declared full-E2E gate;
  missing, skipped, stale or inconsistent evidence is not admitted.
- Synthetic CLI tests cover identity, status, schema, artifact integrity,
  privacy-safe diagnostics and read-only operation. The publish allowlist
  admits only the two new script names.
- `references/acceptance-evidence.md` documents the opt-in interface and its
  limits, linked from final review. `EVIDENCE_CONSISTENT` establishes only
  consistency of supplied claims and bytes, not genuine execution, complete
  coverage, live Git state, product acceptance or release approval. The
  handoff snapshot validator retains its existing contract.

## 2.62.0 — 2026-12-31

Reviewed 293 local records from at least 9 sessions. Of these, 61 lack a
session ID and contributed no independent votes. Applied 20 records from
5 identified sessions and retained the reasons for declining the other 273
in the local archive.

- Recheck disk capacity during long stages and before large evidence writes.
  The existing preflight now includes a runnable per-filesystem budget check.
- Isolate synthetic settings per subprocess and test effective defaults after
  configuration loads.
- Verify real focus loss between tabs on neutral pages before attributing a
  failure to the application.
- Test whether an overlay hides a control and whether it intercepts input
  independently.

## 2.61.0 — 2026-11-03

Owner-requested prompt audit (anthropics/skills `prompt-audit.md`). Only
findings with a repository-grounded or documented-pattern basis are applied;
conflicts involving authorization, safety or unordered history stay open for
the owner. Hard rules, autonomy tiers and routing-table defaults are unchanged.

- `references/model-roles.md`: drop the stale "native `task` accepts `model`
  only for `seance`" claim and the unpinned-dispatch fallback; defer to the
  live task schema and `references/omp.md` § Per-spawn model routing. A
  rejected pin stops the dispatch. The `omp -p` exact-route runner stays.
- `references/consolidation.md`: describe the archive helper's real guarantee
  — all dispositions validated before writes; archive append and journal
  rewrite are separate, so an interrupted move may need recovery — instead of
  "all-or-nothing".
- `SKILL.md`, `references/feedback-loop.md`, `references/pipeline.md`: replace
  numeric output ceilings (≤15-line digest, ≤30-line SUMMARY, one-line
  proposals) and "don't retell reports" with content requirements: material
  evidence, verdicts and uncertainty, kept scan-able. Record formats (PLAN
  status line, JSONL entries) are unchanged.

## 2.60.0 — 2026-11-02

Owner-requested review of both local journals: 90 input records from at least
21 originating sessions (4 records lack session IDs). 18 records applied;
72 dispositioned as covered, superseded, refuted, project-specific, or lacking
independent-session evidence. One maintenance preflight-conflict event is
archived separately. Original observations remain local; none enter the public
distribution. Hard rules, autonomy tiers and routing-table defaults are unchanged.

- `references/omp.md`: replace the obsolete blanket prohibition on ordinary
  per-call pins with live-schema routing, override-conflict and approval gates.
  Confirm every specialist's route; separate requested, host-confirmed and
  self-reported identity. Record served tier from receipts, not configuration;
  an owner-counter discrepancy halts further billed dispatch until resolved or
  explicitly authorized. `SKILL.md` links this branch and updates the ledger.
- `references/spec-traps.md`: prove trusted signals reach their consuming
  function; bind shared-surface acceptance and rework to the canonical full
  relevant suite on the exact candidate, falling back to the project suite
  when its scope cannot be established. Distinguish CI eligibility, executed
  jobs and deployed runtime; inspect disabled/filtered/zero-step runs before
  claiming release evidence. Reuse the existing executable Local citation
  gate rather than duplicate its manifest contract.
- `references/pipeline.md`: same-family P2 findings now trigger the existing
  convergence cap, not only MAJORs; require a class-level invariant and
  category evidence before another review. The bounded retry cap stays intact.

## 2.59.0 — 2026-10-29

Owner-requested adoption of an external idea (mattpocock/skills#1341: start
subagents with a fresh context, not a fork), reframed by the owner: in the
owner's runs workers have not inherited the head's context, and inheritance
is worth exploring rather than only forbidding. Source check of the Codex
runtime: the v1 `spawn_agent` `fork_context` defaults to fresh, while
MultiAgentV2 `fork_turns` defaults to a full-history fork.

- `references/execution-backends.md`: context inheritance is measured per
  host and set per spawn where the API allows it (`fork_turns: "none"` on
  MultiAgentV2); a host without the option relies on its documented behavior
  (a canary can show inheritance, never freshness), and its checks are not
  independent without documented fresh starts. Forking is an opt-in
  experiment for executors and explorers with a role-boundary preamble
  (openai/codex#24150), never for verifiers or reviewers; widen it only after
  a fresh-versus-fork comparison.
- `SKILL.md`: pointer in § Divide by context; the agent ledger records
  `context (fresh/fork)` per dispatch.

## 2.58.0 — 2026-10-29

Owner-requested follow-up consolidation of 14 records journaled after 2.57.0
(13 here from two sessions, one in the `.claude` edition). Two clusters met
the two-session bar: 5 records applied, 2 already covered, 7 pending (single
session or project-specific).

- `references/pipeline.md` runtime-lock contract: in a persistent tool shell,
  acquire/work/release runs inside an explicit child process, preserving the
  existing generation-checked, race-safe recovery requirements (two sessions).
- `references/pipeline.md` spec template: the Decisions grep for tests pinning
  the old behavior covers every test tier, including DB-backed and browser
  specs the executor cannot run, and earlier tasks' diffs in the same session
  (two sessions).

## 2.57.0 — 2026-10-29

Owner-requested consolidation of both editions' journals (46 pending records
from ten sessions, plus two events from this run). Promoted clusters seen in
at least two sessions; the environment-allowlist clause is a single-session
corollary of the existing fail-closed rules. 20 records applied, 16
already-covered records dispositioned without new text, 10 left pending
(single session or project-specific). Hard rules 1–5, autonomy tiers and the
routing table are unchanged.

- `scripts/venue-header.py` (+ test): generates the reader and executor venue
  headers from measured `rev-parse` values and refuses a root that is not the
  repository top level. The prose rule "supply measured root/HEAD to
  shell-less readers" failed in at least four sessions, so it is now a helper;
  `SKILL.md` and `references/pipeline.md` point at it.
- `references/pipeline.md`: cleanup is a removal with consumers — grep task
  tools, runbooks, STATUS/handoff and receipts before deleting a worktree,
  branch, cached image or cache; snapshot branch SHAs before worktree removal
  (a manager deleted 25 branches while reporting success); measure reclaimed
  space with `df` (two sessions). A fact or decision changed after dispatch
  is re-dispatched as a contract change, with the docs and tests pinning the
  old value in the same task's update set (two sessions).
- `references/spec-traps.md`: async work outliving its scope adds late
  completion across identity changes to the scenario matrix, with identity
  fencing, lock/sentinel re-arm and write quiescence before cleanup (two
  sessions, five rejections); environment gates are positive allowlists;
  raw diagnostic capture is credential-bearing and secret-absence checks
  match extracted values, not a shape regex (three sessions).
- `references/execution-backends.md`: heads, executors and their sub-workers
  share one provider rate limit; executors spawn no sub-agents without a
  granted fan-out budget (two sessions).
- `references/consolidation.md`: the fresh verifier recomputes every numeric
  claim of the new CHANGELOG entry with a parser; sessions without an ID are
  unknown, so counts read "at least N" (an over-count recurred in this run
  after the 2.53.0 one).

## 2.56.0 — 2026-10-28

Owner-requested consolidation of one session's feedback (ten points) plus a
filtered pass over an owner-supplied improvement list. Hard rules 1–5,
autonomy tiers and the routing table are unchanged.

- `SKILL.md`: a GO on each change is not a GO for release — shipping needs a
  fresh full-delta review on the exact SHA (three per-change GOs were
  overturned by the final review in one session); a hand-repeated release-gate
  preflight (disk, stand lock, runtime context, temp cleanup, exact-SHA
  checkout) becomes the project's `stage start` after its second manual
  repetition (repeated ~10 times by hand); rework and retries get
  attempt-suffixed reports; on OMP a read-only worker's report is persisted
  with `cp agent://<id> …`.
- `references/pipeline.md`: ambiguous owner markup that removes page
  structure (title, navigation) needs one confirmation before production,
  even under a standing "don't ask" instruction; secondary-text removals do
  not. Executors re-run the final verify on the committed tree and paste a
  receipt (HEAD, empty porcelain, command, exit code). A release gate holds
  its shared stand: no executor verify on it meanwhile, heavy agents drained
  for timing-sensitive gates (S84 failure, S87 success). Final review runs on
  the SHA that ships; a later commit invalidates it.
- `references/spec-traps.md`: migration pre/postflights name database
  objects by a scout quote from the migration file, never from memory (two
  wrong names in one session). A performance re-measure reuses the baseline
  method verbatim with an interleaved same-stand A/B pair (25% run-to-run
  spread).
- `references/model-roles.md`: Nemotron Ultra free route confirmed for code
  census; never verdicts or unedited drafts (an invented threshold; a static
  GO that missed a MAJOR); its SQL needs a head read and an applied-migration
  run (S66, S87).
- `references/omp.md` (now "OMP supervision and session controls"):
  per-spawn model routing as record → session override → spawn → restore →
  ledger; persisting read-only reports; the head cannot compact itself —
  tell the owner at session start (`/compact` or an approved lower threshold);
  the notice is also always loaded from `SKILL.md` § Communication discipline.
- Improvement list, adopted only where evidence exists: attempt ledger
  (attempt-suffixed reports; the task→attempt→artifact record already lived
  in `execution-backends.md`), typed execution receipts (as the fixed
  committed-tree receipt fields, not a validator script yet), reusable
  workflow recipes (as the `stage start` promotion). Not adopted: enforced
  ownership and its fault-injection suite (need a runtime ownership adapter;
  `session-handoff.md` already fails closed without one), inbox integration
  (platform feature), dependency gate checker and execution telemetry (no
  observed failure; the agent ledger covers per-session accounting),
  feedback → evals (already in `feedback-loop.md` and `consolidation.md`).

## 2.55.0 — 2026-10-27

Owner-requested journal consolidation (24 records, 18 from three sessions
after 2.53.0) plus adoptions from Anthropic's "Building agents: When to fold
subagents into your main agent loop" (2026-10-22). Hard rules 1–5, autonomy
tiers and model routing are unchanged.

- `references/spec-traps.md`: a fix to a heuristic grammar, parser, matcher
  or classifier is specified against its input category — stated invariant,
  generated category matrix (missed and spurious), differential harness with
  closed allowed deviations, guard rows green on base, design-contract dry run
  (two sessions; one parser family took seven review rounds). Gate
  preconditions and exemptions name known baseline failures as a category
  predicate plus the clearing commit (two sessions). The cause-is-hypothesis
  trap now covers behavioral premises inherited from a session handoff (four
  sessions).
- `references/pipeline.md`: convergence cap — after the second same-family
  MAJOR stop witness patching and re-spec against the category; after three
  failed review rounds re-scope instead of patching. Acceptance over a corpus
  reports per-case flips in both directions and runs nondeterministic cases
  at least twice (article). Fix to the 2.53.0 venue rule: a shell-less reader
  echoes the supplied venue marked "supplied, not measured" and is never asked
  for command output; counts go to a shell-holding worker or head bookkeeping.
- `SKILL.md` § Orchestration shape: divide by context, not by role chain — a
  separate worker only for a fresh context, parallel independent slices, or
  different tools/permissions/model; chained steps over one small surface go
  to one worker with a bounded recon phase; verification stays separate
  (article).
- `references/consolidation.md`: retiring a rule compares per-case flips and
  runs nondeterministic cases twice (article).
- Not adopted from the article: folding scouts and executors into the head's
  own loop — it conflicts with hard rules 1–2, which only the owner can change.
- Dispositions: 13 applied, 2 already covered (caller census in spec-traps;
  manual handoff without auto-launch in session-handoff — that record's
  review-archive and CI-only-publication parts are one owner's close-out
  preference, not promoted), 9 pending (single-session).

## 2.54.0 (candidate, not installed) — 2026-10-26

Research-driven refinement of v2.53.0. This is a **local artifact**;
no user machine, live repo, runtime lock or remote was changed.

- Introduce `references/session-handoff.md` on both editions: fresh four-block
  NEXT-SESSION; frozen JSON state + digest; RELEASE / CLAIM / ACK with a
  fail-closed manual fallback, measured Git state and live-worker inventory.
  A receipt or expired lease is NOT enforced exclusion (fencing remains a
  separate runtime implementation and must be verified before automation).
- Add `scripts/handoff-validate.py` with offline tests. It checks snapshot
  structure, checksum, branch and HEAD, RELEASE/ACK consistency — and
  explicitly does NOT claim to check ownership, active writers or approvals.
- Preserve all five hard rules and autonomy tiers. No automatic takeover,
  new background service, model role change or weakening of security gates.
- Claude edition retains the earlier lean layout and conditional references;
  `.agents` retains its original behavior outside the handoff path.
- A single canonical edition plus sync/install automation remains follow-up
  work after both editions pass A/B tests; do not symlink them blindly.


## 2.53.0 — 2026-10-26

Owner-requested journal-driven maintenance over the 69-record relay journal;
a local instruction version, not a publication claim. Session provenance for
records without `session_id` was taken from their recorded task prefix; one
head and its relay count as one session.

- `references/model-roles.md`: native OMP `task` accepts `model` only for
  `seance` (four sessions) — pin through the installed `omp -p --model` runner
  with the no-fallback overlay, or dispatch unpinned and ledger the
  self-reported model. Luna boundaries from three sessions: no large-file
  positional inserts, no long-line reads without grep extraction and
  line-number checks, no image verdicts; UNVERIFIED core sections go to Sol
  once.
- `references/pipeline.md`: the dispatch envelope pins an absolute venue and
  HEAD, requires the worker to echo `rev-parse --show-toplevel HEAD` first and
  to use absolute paths or `git -C`; the head rejects reports with a missing or
  mismatched venue (three sessions read a stale worktree or default cwd). The
  spec template's Decisions field now carries the pinned-old-behavior grep and
  the authorized test-to-update set — the prose census rule existed and failed
  again in three sessions.
- `references/spec-traps.md`: a cause named by review or recon is measured on
  the failing surface before a DoD depends on it, a diagnostic reproduces the
  exact recorded failure shape first, and a fail-closed claim is traced through
  later consumer overrides. The rendered-browser rule now requires the touched
  module's browser specs on base and candidate and client-side navigation.
- Dispositions: 24 applied, 16 already covered, 24 project-scope product or
  harness traps (not transferred to any project file by this run); 5
  single-session general lessons remain pending. Hard rules are unchanged.
- Owner instruction: remove the inactive `gpt-5.3-codex-spark` route from
  `references/model-roles.md` and `references/codex.md`; live supervised
  micro-iterations go to Luna (or the Claude fallback). The micro-iteration
  discipline (one invariant per call, stop after RED, reroute triggers) is kept
  without the model name.
- Owner instruction: GLM-5.3-Flash (`zai/glm-5.3-flash`) is paused — removed
  from the SKILL.md executor row and the Medium tier; `model-roles.md` keeps a
  one-line "never route until re-enabled" entry.
- Owner instruction: name the free OpenRouter pool in `model-roles.md` §
  Free OpenRouter pool — Nemotron 3 Ultra (text cross-checks), Nemotron 3.5
  Super VL (visual triage) and Nemotron 3.5 Lightning (bulk classification),
  with the provider's logging notice turned into an egress limit and a
  no-silent-paid-variant rule. SKILL.md points there instead of "remain
  unchanged".
- Limitation: the census and browser-gate rules are still prose; a spec-check
  gate for them is not part of this version.

## 2.52.0 — 2026-10-25

Owner-requested journal-driven maintenance; a local instruction version, not a
publication claim.

- Promote two multi-session relay clusters into the free-route guidance in
  `references/model-roles.md`: a free route that passes smoke can still fail at
  task scale (explicit short deadline, checkpoint commit, artifact-existence
  check before successor dispatch, escalate stalled critical-path work to a
  stronger route), and a free VL verdict — PASS or FAIL — is a hypothesis that
  needs the head-opened image, a capture-method check and re-verification on a
  reliable vision route.
- Disposition a 15-record native batch from a single orchestration session:
  ten project-scope traps returned to the owning project dossier; five
  generalizable single-session lessons retained in archive for corroboration.
  No native record met the two-session promotion gate; hard rules, routing
  table and pipeline are unchanged.
- Relay journal 66 → 61 pending; native journal 0 pending. Raw journals,
  archives and this history remain local.

## 2.51.0 — 2026-10-23

Owner-approved OMP reference for selective ongoing advisors, separate WATCHDOG
priorities and deterministic event hooks, grounded in official documentation.
Preserve fresh-context acceptance, model/provider authorization and actual gate
results; no feature, dependency or configuration is enabled by this update.

Review six new local records: four already covered, one migration-version
collision corroborated by a retained independent-session observation, and one
navigation-race singleton not promoted. Refine only the owning migration clause
with current cross-branch/ledger census and executable uniqueness, preserving
execution-time allocation and effective-definition tracing. Journal originals,
verification evidence and this maintenance history remain local. Commit only
this batch's operative skill/reference changes; no remote publication requested.

## 2.50.0 — 2026-10-22

Owner-requested maintenance of 124 pending records; this is a local maintenance
version, not a publication claim.

- Replace the guessed disk floor with a task-local executable capacity budget
  for concurrent workloads and the failed-gate/repair/rerun cycle.
- Require a per-runner target/precondition matrix and executable preflight when
  reusing or retargeting a verification venue; retain refusal and ownership gates.
- Bind shared UI changes to the canonical collected consumer suite, including
  strict API mocks and shell/layout coverage, with collection/execution accounting.
- Fifteen observations from independent identified sessions support these three
  changes. Disposition every reviewed record; retain raw evidence only locally.
- Preserve native edition differences, main skills, routing and unrelated work.
  Commit only this batch's operative reference hunks; keep history, journals and
  review artifacts uncommitted. No remote publication authorized.

## 2.49.0 — 2026-10-18

Owner-requested maintenance of 33 new native feedback records; this version
label describes local instruction changes, not publication.

- Reuse the exact local citation checker before source quotations or identifiers
  determine binding contract requirements in executor specs; retain its schema,
  independent verification, semantic limits and existing report coverage.
  Repository files and out-of-tree task evidence retain separately scoped
  original roots; no evidence relocation or path-containment bypass.
- Apply the existing long-check lifecycle contract to the external-worker launch
  itself, owned by the head; distinguish host deadline from worker CLI bound.
- Four pending observations support the two scoped changes; the launch family
  also uses one retained independent-session archive observation. Native copies
  and repeated incidents never add session credit.
- Preserve main skills, routing, hard rules, native differences and unrelated
  local work. Archive reviewed records with explicit individual dispositions;
  raw feedback, changelog and verification evidence remain local and uncommitted.
- Source/instruction checks do not establish live external-runner reliability
  or measured model-quality improvement. Commit only this batch's operative
  reference hunks; no remote publication is requested.

## 2.48.0 — 2026-10-17

Owner-requested maintenance of 45 pending native journal records; this version
label describes local maintenance, not publication.

- Use six observations from five identified sessions to refine long-gate
  deadlines/join evidence, smoke mode coverage and discriminating controls;
  each promoted family has evidence from two independent sessions.
- Merge only the owning pipeline and smoke-check clauses; preserve main skills,
  routing, hard rules, unrelated source work and native-edition differences.
- Require task-local executable proofs instead of assuming universal timeout
  semantics or inferring arbitrary runner modes with a generic helper.
- Archive reviewed entries with individual reasons after validation; preserve
  prior archive bytes and any later concurrent appends. Keep raw feedback local.
- Instruction/source checks do not establish live runner behavior or measured
  model quality. Commit only this batch's operational reference changes;
  changelog, summaries and verification evidence remain local and uncommitted.

## 2.47.0 — 2026-10-16

Owner-requested journal maintenance batch; this version label does not claim
publication. Review 33 pending records across the two native installations.

- Promote two independently identified shared-lock incidents into one scoped
  lifetime, bounded-wait and race-safe recovery contract in each pipeline.
- Preserve live/unknown holder protection, all prior clauses, native edition
  differences and the main skill byte-for-byte; add 981 bytes per reference.
- Archive the 33 reviewed records with individual dispositions, plus one
  corrected maintenance readiness event; preserve raw evidence and peer appends.
- Structural, privacy/package and fresh independent instruction-case checks
  pass. These are source checks, not live lock or measured model-quality proof.
- Keep local changelog, summaries, journals and verification reports uncommitted;
  commit only the new operational instruction hunk. Preserve prior local work.

## 2.46.0 — 2026-10-15

Owner-requested source-first review of the skill and the attached Deep Research
summary. Runtime mechanisms were checked against Orca's official skill/docs,
Hermes skills/bundles documentation, Herdr skill and AWS CLI Agent Orchestrator
quick start; social-media throughput/cost anecdotes remain unverified.

- Add an **optional** capability-first backend reference; separate instruction
  bundles from actual worker lifecycle, with version-matched Orca dispatch and
  evidence/cleanup gates. No new platform or dependency is assumed or installed.
- Resolve the task-branch vs main conflict: no executor lands directly on main;
  no push/merge/deploy without action-specific authorization. Parallel work and
  background notifications are conditional on measured host support.
- Make loop triggers, `/goal`, model routing, resource checks and Codex CLI
  assumptions conditional. Safety refusals do not trigger model-shopping.
- Narrow external-runner path permissions and disallow recovery-by-push;
  preserve independent acceptance and explicit unverified verdicts.
- Refresh the README and fix the feedback review-trigger reference. Offline
  unit/contract checks are not production/runtime interoperability evidence.
  No publication, feedback journal or project data accompanies this ZIP.

## 2.45.0 — 2026-10-15

Owner-requested review of 30 native feedback records; the other native journal
had no pending entries. Two observations from distinct identified sessions
support one release-gate fail-open family. Ten records without session IDs
remain unknown; a corrected process diagnosis supplies no extra occurrence.

- Extend the existing gate-mutation DoD with a scoped executable bypass matrix:
  fixed acceptance policy independent of caller options, rename/deletion and
  structural configuration checks, mode coverage, authoritative CI attempts,
  and fail-closed evidence retrieval, with an accepting control.
- Keep the rule in the matching reference in each installation, preserving
  all original clauses, main skills, routing and edition-specific guidance.
- Give every reviewed record an explicit disposition; archive through the
  locked fingerprint-matching helper only after verification. Keep unique
  evidence, later peer appends, and pre-existing archive bytes intact.
- Checks cover source preservation and synthetic instruction scenarios, not
  live release behavior or measured model quality. No publication is requested.

## 2.44.0 — 2026-10-13

Owner-requested consolidation of 43 pending native records plus one resolved
maintenance observation. Six snapshot observations
support two scoped merges across independently identified sessions; 37 retain
explicit covered, project-specific, unsupported, or below-threshold reasons.
Seven unknown originating sessions contribute no independent promotion credit.

- Scope resource headroom to the named commands and measured runtime capacity;
  preserve feasible work while keeping required verification incomplete until
  evidence exists. Keep exact cleanup authorization and preserved-service checks.
- Reconcile dispatch envelopes with required resource lifetime and target access;
  require task-local effective-target evidence after runner configuration,
  before fixtures or traffic can reach a protected resource.
- Preserve every unrelated clause and native-edition difference. No generic
  helper can infer arbitrary runtime footprints or target-selection semantics;
  task-local executable assertions remain necessary. Scenario review validates
  instruction decisions, not measured production or model performance.
- Archive only the reviewed snapshot through fingerprint-matched locked writes;
  preserve raw observations and later peer appends. Keep journals, reports and
  this changelog local; commit only the two operational reference sources.

## 2.43.0 — 2026-10-09

Owner-requested consolidation of the current 27-record native snapshot
(27 Codex, zero Claude), plus eight reviewed same-session maintenance observations.
Two independent citation incidents apply; the other 25 snapshot entries and
eight maintenance entries retain complete evidence and explicit dispositions.
Fourteen legacy records have unknown originating sessions; task counts,
retries and unknown identities do not add independent recurrence.

- Promote the repeated local file/line citation check into a small read-only
  standard-library helper instead of restating the existing grounding rule.
  A strict manifest binds each literal quote to its exact source line; invalid
  schemas, unsafe paths and wrong lines fail without partial success.
- Add one conditional gate beside the existing grounding rule for synthesis
  and review reports; preserve semantic review, snapshot/source limitations,
  every old clause, both main files and edition-specific operating rules.
- Keep project-specific policy and unverified model/timing heuristics local;
  no OMP/model routing changes, package installation or public publication.
- Keep the journal and this changelog local; commit only operational skill
  sources, helper and meaningful contract tests. Later appends remain
  pending under native fingerprint-matched archival.

## 2.42.0 — 2026-10-08

Owner-requested consolidation of 224 native snapshot records (121 Codex,
103 Claude), plus five maintenance observations from this session. Fourteen
snapshot dispositions apply to this version: six implement explicit owner
model policy and eight support the repeated receipt/manifest shape family.
The latter has two verified originating sessions; retries, unknown IDs and
this maintenance session are not counted as independent origins. Covered,
project-specific and below-threshold records retain their complete original
evidence and explicit reasons. Canonical archive duplicates are preserved;
matched dispositions and newly appended archive rows are counted separately.
Later peer appends remain pending.

- Align current default routing with Luna/Haiku 5.5, GLM 5.3 Flash/Sonnet 5.5/
  Sol 6.1, and Sol 6.1/Opus 5.5. Preserve explicit optional-model safeguards;
  remove retired automatic routes and unverified numerical comparisons.
- Promote repeated receipt-shape inspection to a small read-only JSON helper.
  It fully parses before resolving an exact pointer, bounds child descriptors,
  suppresses scalar values, and rejects duplicate keys and nonfinite numbers.
  Shape inspection does not prove schema validity or task-specific semantics.
- Pin exact OMP selections for smoke evidence; judgment has a separate role
  and fallback chain. Local OMP routing removes unintended Opus escalation
  and the exhausted judgment route, disables unused llama.cpp discovery, and
  preserves every free OpenRouter identity. No plugins are installed.
- Verify helper behavior and clause preservation in both native editions.
  OMP 18.8.4 runtime receipts establish successful tool reading and synthetic
  semantic search; they do not establish all provider quotas or every Doctor
  check. Later binary versions require a separate current-state observation.
- Preserve hard rules, autonomy boundaries and distinct native editions.
  This changelog entry and all journals remain local and outside the commit.

## 2.41.0 — 2026-10-04

Owner-requested native-journal consolidation: 40 snapshot records across two
installations. Six independently supported Claude observations inform three
localized merges; covered, unknown-provenance, and below-threshold records
retain their original evidence with explicit dispositions. Later appends
remain pending. This changelog entry is local and excluded from the commit.

- Trace mandatory final-review criteria to exact primary acceptance lines or
  established repository invariants; identify broader suggestions separately.
- Require producer-shaped, nonoverlapping raw/classified/unclassified count
  reconciliation as executable task evidence; qualify subset coverage.
- Verify effective fixture inputs after relevant transformations and prove
  the intended boundary is reached before accepting a probe.
- Preserve each installation's defaults, hard rules, and original directives.
  No global wrapper can interpret arbitrary producer formats or fixture
  semantics; task-specific executable assertions remain required. Static
  instruction checks establish clause coverage, not measured agent behavior.

## 2.33.0 — 2026-09-05

Consolidation of 210 pending events from two local feedback journals, plus one
fresh isolated compiler/test-discovery replay recorded during this update.
Existing rules remain the authority for covered failures; project-specific
and insufficiently independent observations are retained in the local archive.

- Reconcile report ownership with native read-only capabilities: the head
  persists complete finals without granting workers unnecessary write tools.
- Replace label-based reconnaissance assumptions with effect and path
  boundaries, including query caches and unavailable shell operations.
- Keep source-shaped review bundles out of compiler/test discovery; verify
  actual collected paths without excluding failing product files.
- Feedback accepts optional, validated `session_id` provenance. Consolidation
  no longer treats task/worker counts or corrected claims as distinct sessions;
  older writers remain usable without fabricated provenance.

## 2.32.0 — 2026-09-04

Consolidation of 254 pending feedback events across the Claude and shared
Fable journals. Repeated cross-session clusters added narrow controls; covered,
project-specific, and singleton events were archived without expanding the
always-loaded surface.

- Worker release now requires exact report-path equality plus a readable
  artifact; status-only and alternate-document handoffs remain non-delivery.
- Build dispatches measure disk after runtime rehydration and verify any
  explicitly authorized exact-path cache cleanup by effect.
- Push/replay sequencing binds snapshots, runners, and authorization to the
  exact tested runtime and `HEAD`.
- Spec gates now cover workspace type diagnostics after focused tests, shared
  consumer/helper migrations, keyed UI state transitions, cross-stage identity
  provenance, and adversarial sibling grammar branches.

## 2.31.0 — 2026-08-26

Consolidation of 79 local feedback events. Existing orchestration and
spec-trap controls already cover the generalized failures; tool-specific,
project-specific, singleton, and single-session observations were archived
without expanding the skill.

## 2.30.0 — 2026-08-22

Consolidation of 130 pending feedback lines. Four truncated JSON records were
repaired, 14 variant categories were normalized, 17 events produced narrow
controls, and 113 covered, situational, project-specific, or singleton events
were archived without expanding the skill.

- Finished executors get one bounded resume attempt; correction ledgers stay
  open through every acceptance item, and exhausted work stops without
  accepting red code or discarding a shared-checkout diff.
- Recovery verification now crosses entry paths, destructive callsites, and
  injected failure layers while proving cleanup and terminal-output redaction.
- Feedback capture now uses a schema-validating, locked append helper instead
  of read-modify-write over the process-shared JSONL file.

## 2.29.0 — 2026-08-20

Consolidation of 65 local feedback events. Repeated cross-session failures
produced two narrow verification controls; covered, project-specific, and
single-session observations were archived without adding speculative rules.

- Scenario matrices now derive from real producers and await boundaries and
  bind each relevant terminal branch to a named, executed test.
- Verifiers receive literal RED or head-command evidence required by the DoD,
  while executor conclusions remain withheld.

## 2.28.0 — 2026-08-18

Consolidation of 15 local feedback events plus a user-supplied account of
company-scale spec-driven agent development. The OpenSpec product and its file
layout were deliberately not adopted; only format-independent controls entered
the skill. Two cross-project environment-isolation events produced one new DoD
gate, while 13 covered or project-specific observations were archived without
expanding the rules.

- Multi-task business changes now have one lightweight `MISSION.md` contract
  for intent, scope, canonical vocabulary, and stable acceptance IDs across
  frontend/backend or repository lanes. Technical task specs remain
  self-contained and map owned criteria to their DoD rather than forking the
  business contract.
- Missing-credential and no-outbound checks now account for dotenv/`loadEnv`
  rediscovery: use an isolated cwd or explicit adapter-off test configuration,
  poison endpoints, and a zero-outbound assertion.
- Consolidation now retires dated rules through representative before/after
  evidence and converts a rule that fails repeatedly after documentation into
  executable enforcement instead of another prose warning.

## 2.27.0 — 2026-08-17

Consolidation of 39 local feedback events plus a user-supplied hybrid-rail
pattern. The raw journal was drained after disposition; narrowly scoped and
already-covered observations remain archived rather than expanding the skill.

- Safety and recovery acceptance now proves both directions: denied cases have
  zero guarded effects, and authorized cases traverse the real production path
  with observable effects.
- Repeatable rails may move repeated, judgment-free stage preflight and
  close-out into a project CLI; agents receive canonical state at start and
  submit structured results at finish.

## 2.26.0 — 2026-08-14

Consolidation of 65 local feedback events. Most observations confirmed rules
already in force or stayed project-specific; the promoted controls close only
the uncovered failure families.

- Treat shared compiler/build outputs and mutable `HEAD` as serialization
  boundaries; amend only after verifying the intended commit is still `HEAD`.
- Require 2 GiB free before tool upgrades or multi-file test/build work, with
  owner-approved cleanup scoped to one exact cache target.
- Add label-independent evaluation contracts and catalog-representation-derived
  PostgreSQL checks.
- Validate feedback categories before append so real events cannot silently
  fall out of consolidation counts.
- Preflight JSON parsers and use the documented host-standard fallback.

## 2.25.0 — 2026-08-12

Consolidation of 217 local feedback events plus a redundancy audit of the
always-loaded skill. Project-specific observations stayed local; tracked rules
contain only generalized control and acceptance predicates.

- Removed repeated model hierarchy and effort guidance from `SKILL.md`; the
  detailed source is now `references/model-roles.md` and `references/codex.md`.
- Moved unique Opus-head constraints into the model reference and corrected the
  final-review route to use fresh Sol for Codex-native work and Opus for
  Claude-native work.
- Added catalog-aware routing, truthful evidence-only completion and status
  reporting, and a bounded handoff after repeated progress-only mechanical
  cascades.
- Classified auto-deploying default-branch merges as production actions.
- Added non-vacuous closed-union evidence, sibling-surface parity, guarded
  terminal-effect binding, faithful PostgreSQL execution, and exact persistent
  migration-checker predicates.
- Removed one DoD reconciliation paragraph fully subsumed by the earlier
  pre-dispatch rule.
- Made pruning a mandatory consolidation step so future reviews remove covered,
  superseded, dated, and misplaced guidance before appending rules.

## 2.24.0 — 2026-08-08

Consolidation of the highest-signal pending feedback plus the current OpenAI
orchestration guidance. The always-loaded file gained only control-plane rules;
task-specific traps went to references.

- **Orchestration shape is explicit.** The head now defaults to manager-style
  orchestration: specialists are bounded helpers, while the head owns state,
  synthesis, and the final answer. Handoff-style routing is reserved for the
  rare case where a specialist should own the rest of the turn, with a named
  return condition. Deterministic flows belong in PLAN.md statuses; model-led
  planning is for the open-ended part.
- **Long work is task-state-driven.** Backlog execution treats tasks, statuses,
  artifact paths, and next transitions as the control plane; transcripts and
  PRs are transport. Report finalization stalls now have a bounded artifact
  deadline and a fresh-verifier escape path instead of indefinite polling.
- **Operational gates are first-class spec content.** Implementation plans that
  touch deployment, live data, auth, billing, dependency installs, release
  sequencing, or rollout must name owner, target environment, quota/resource
  limit, rollback path, staging proof, release gate, and close-out evidence.
- **Codex/Spark failure modes are pinned.** Linked-worktree Git metadata
  failures do not justify weakening the sandbox; Codex authors and verifies,
  then the orchestrator commits after review. `codex exec resume` is banned
  when sandbox/approval settings cannot be pinned. Spark work is split by one
  invariant or artifact, stops after RED in strict TDD, and reroutes after one
  compaction, broad scan, or missing artifact.
- **Two repeated DoD traps were promoted.** No-network tasks preflight nested
  `npx` calls and treat install warnings as stop conditions. Exact-answer,
  routing, and language-boundary changes require adversarial positive,
  negative, blank, duplicate, and Unicode-boundary controls.

## 2.23.0 — 2026-08-03

Two reusable operating gaps were closed without duplicating the source
checklist. Five fresh baseline routing trials had all found the prior Codex
guidance ambiguous: GPT-5.6 was one undifferentiated route, with no task,
cost, latency, risk, or Standard/Fast distinction.

- **Context now has an explicit budget.** Load the task contract and user
  intent first, followed by project invariants, directly affected code or
  contracts, relevant tests and verification evidence, and recent decisions
  and supporting docs. Expand only to resolve a named uncertainty; summarize
  bulky raw output instead of carrying it through the pipeline.
- **Codex routing is tiered and measurable.** Luna handles clear, repeatable,
  high-volume work; Terra everyday production and read-heavy work; Sol complex,
  ambiguous, high-value and high-risk work; Spark only live user-supervised
  micro-iterations. Model, reasoning effort, and speed are separate choices;
  Standard is the default and Fast mode requires a named latency reason and an
  acceptable 2.5x credit cost for about 1.5x speed. The detailed task map now
  has one source; Spark requires current-catalog availability with Luna Standard
  as its default fallback, while effort follows each model's support (`max` is
  reserved for measured single-agent need and `ultra` is never auto-routed).

## 2.22.0 — 2026-08-03

Consolidation of the 37 entries logged since 2.21.0 (2026-07-26..31, five
projects): 13 applied, 22 archived as confirmations of rules already in force,
2 rejected as narrow single-session tactics; log drained to zero. The user also
supplied *The Rewrite Method* as an explicit source: two non-duplicate principles
were promoted, while its independent-review verdict was adapted to preserve the
orchestrator's rule that judgment stays with the head.

- **Recovery matches the actual failure.** A reclaimed transcript no longer
  makes same-agent resume a plan dependency: a fresh successor audits on-disk
  work against the self-contained spec before editing. User-stopped work is a
  decision fork, not an automatic retry. After a host-level resource death,
  fan-out stops in favor of one synchronous agent, direct deterministic gates,
  and durable per-task state.
- **Read-only includes untracked files.** Mutating probes get an explicit temp
  store outside the repo; the orchestrator re-checks `git status --porcelain`
  instead of trusting the scout's claim that it wrote nothing.
- **Venue claims have evidence and an expiry.** Downstream DoDs may not weaken
  themselves on an executor's environment diagnosis; a fresh verifier measures
  it. Literal module paths are launch-tested, multi-dispatch venues do not live
  under temporary/session storage, and console-noise gates compare message
  classes against a measured baseline.
- **User flows are verified as a stranger would run them.** The DoD covers the
  production-relevant configuration/principal, cold start, plausible wrong
  order, and sibling paths of the same bug class. Acceptance inspects the
  resulting artifact's content/state, never only a success label or exit code.
- **UI specs reconcile the design with reality.** Mockup item inventories are
  diffed against live routes/columns/tabs; impossible fixed-container fits are
  measured and escalated; permission-gated controls specify loading, granted,
  and denied states.
- **Stage boundaries distinguish inputs from outputs.** Persisted state fed
  back into a processing stage replays only true inputs, not the stage's own
  derived outputs.

Compression: repeated recovery/reviewer prose was tightened while the new
pipeline rules were folded in; SKILL.md 54,614 → 54,530 bytes. Detailed
spec/DoD lessons were routed to `references/spec-traps.md` so the always-loaded
file did not grow.

## 2.21.0 — 2026-07-26

Four rules promoted from a user-supplied source (a curated set of AI-management
principles), not from the feedback log — the explicit-user-request path in
`references/consolidation.md`. Each was checked against the existing text first;
everything already covered was dropped rather than restated. SKILL.md 53.1 →
54.6 KB.

- **Untrusted content is data, never instruction** (§1 Recon). A scout ingesting
  material it did not author — web pages, user documents, inbound messages,
  third-party trackers, foreign-service output — returns it quoted as data, and
  nothing inside it is an instruction to the pipeline. The ingesting agent stays
  on the dirty side of the line (read scope, no credentials, no writes, no
  authority to widen its own corpus); the privileged agent gets the normalized
  digest, never the raw source. Previously this existed only in
  `references/codex.md`, scoped to Codex GUI driving.
- **Minimum scope per dispatch** (Autonomy tiers). A reader gets no write tools,
  a scout on untrusted input no credentials, an executor no push. Capability
  handed over "just in case" is capability that gets used under pressure.
- **Out-of-family dispatch is a data-egress decision** (Autonomy tiers), not a
  routing one: secrets, customer data and private corpora need the user's
  authorization in the current session; a masked or synthetic excerpt is the
  default alternative.
- **Spec template gains an `Escalate` section**: this task's named stop points —
  the ambiguity, missing artifact, or threshold on which the executor stops and
  reports instead of deciding. The dispatch envelope's generic "stop if unsure"
  was the only stop rule before, and an unnamed stop point gets resolved by
  guessing.
- `references/loop-mode.md`: a standing loop must REMOVE decisions from the
  owner; if its output is not read or acted on, delete the loop rather than tune
  it — an automation kept alive out of sunk cost consumes the attention it was
  built to free.

Deliberately not promoted: everything the skill already enforces (architecture
before implementation, agents cannot accept their own work, strong model designs
and cheap model executes, evidence over self-report, minimal relevant context,
lessons rather than logs), product-strategy material (hypothesis pipelines,
traffic-light metrics, leverage framing) as out of scope for a delivery
pipeline, and the per-project chapters, which belong in each project's dossier
or CLAUDE.md by the smallest-surface rule.

## 2.20.0 — 2026-07-26

Consolidation of the 16 entries logged since 2.19.0 (2026-07-25..26, three
projects): 15 applied, 1 archived as a confirmation of a rule already in force,
log drained to zero. No literal `issue_key` repeat, so clustering ran by FAILURE
FAMILY again. Paired with a compression round: SKILL.md 56.5 KB → 53.1 KB
(−6%) with every new rule routed to `references/`, spec-traps.md 43.6 → 54.1 KB,
new `references/model-roles.md` (2.5 KB).

Headline promotion — **a spec may not freeze a claim it never measured.** Six
entries, three projects: a regression guard listing an expected-pass phrasing
nobody ran at the baseline (it failed there too, turning an untouched
pre-existing gap into a verifier FAIL); a verbatim third-party conflict-clause
option key that belongs to a sibling method in the pinned release; a DoD grep
demanding zero matches for a prop name an unrelated component already owns,
making the gate satisfiable only by violating the spec's own Boundaries; an
owner-facing registry document carrying four wrong anchors into speccing range;
two scouts disagreeing on which migration owns a gate, with the wrong one
already published in an addendum; and a hoist ordered against two cited
declaration lines while two later usages of the same identifiers went
unenumerated. Every number, option key, path, and behavior a spec states is now
produced by a command run at spec-writing time — or restated as a goal for the
implementer to bind — and paths enter specs by paste, never retyped.

Second family — **a new member of a category is not wired into the category's
existing consumers.** A persisted column shipped with a migration, both row
types, converters, UI and 24 green tests but was absent from all three SELECT
column lists, so the value never came back after a reload (fixtures build the
object by type definition and bypass the query layer): adding a persisted field
is a round-trip category, enumerating readers as well as writers, with one test
through the query-BUILDING layer. A new child table was never walked against the
parent's existing soft-delete path, leaving live rows under a deleted parent.
And the no-unconsumed-surface rule now binds at FIELD granularity, with the
producer task named for anything deferred to a sibling spec.

Third family — **one behavior, two owners, no tie-break** (new spec-traps
section). A component ordered to collapse itself while its parent was ordered to
unmount it raced its own result rendering; a component built for a daily surface
was reused on a weekly one and kept the first surface's time scale in its copy.
A spec handing two components authority over one lifecycle or one string now
states which wins.

Also promoted: a test double that RECORDS a write without APPLYING it (a router
mock that never updated the read-back) hides every round-trip bug in that
channel; "reuse the neighbouring pattern" names the property being borrowed AND
states the new code's own failure contract, since copying a neighbour propagates
its swallowed error; gate/Steps reconciliation is an explicit pre-dispatch pass,
because the token-ban-grep vs negative-assertion contradiction shipped again
while already documented. Pipeline mechanics (SKILL.md): the stop-and-ask on a
foreign writer re-syncs stale MISSION context, not only file conflicts — one
such question surfaced a full scope pivot.

Compression: the full synthesis-grounding and visual-DoD rules moved verbatim
into spec-traps § DoD gates (SKILL.md keeps the headline plus a pointer),
per-model strengths and refusal behavior moved to `references/model-roles.md`
(the routing table and the Fable-refusal reroute stay inline), and the §4
recovery paragraph became a five-case bullet list. Clause-level audit of the
rewrite restored one dropped category example and one scoping clause; no other
directive changed.

## 2.19.0 — 2026-07-25

Consolidation of the 25 entries logged since 2.18.0 (2026-07-24..25, five
projects): 23 applied, 2 archived as confirmations of rules already in force,
log drained to zero. One literal `issue_key` repeat, so clustering ran by
FAILURE FAMILY again. SKILL.md +3.0 KB (pipeline mechanics only), spec-traps.md
+8.1 KB (every spec/DoD lesson).

Headline promotion — **a measurement is a claim about the act of measuring, not
about the thing measured.** Five entries, four projects, one shape: the number
was true of the query, the window, or the tree that produced it, and false of
the system. A scout's "26 runs, one unclosed" over 87 days became 27 unclosed
once the run id was joined across all 152 events — after the wrong figure had
reached the user and an owner-facing document; so every "N of M" now states M
from its own `COUNT(*)` and names the join key. A `git log -3` hid the
fourth-commit-back implementation of the task about to be re-specced — ranges
`base..HEAD`, never fixed windows. A baseline probe built off a dirty tree
compiled another session's uncommitted fix for the very defect being baselined
and reported it absent — a baseline pins its artifact to a sha. And a
`0.6 × topScore` floor was frozen over an un-normalised fusion sum whose scale
nobody measured, silently reversing a per-document cap an earlier MAJOR fix had
introduced (invisible to 1143 green tests): a ratio threshold is a claim about
the SCALE, so recon reports the distribution — including the value for the class
the threshold must NOT exclude — or the spec defers the number.

Second family — **a declaration is not a location, and a digest is not a
shape.** `Project.timezone: string` froze the access path `project?.timezone`
while the value lived at `project.settings.timezone`; a hand-maintained types
file declared the same table twice and the converter imported the OTHER
declaration; a digest's item COUNT licensed a spec prescribing a per-item icon
for a registry with no icon field at all; a scout established a document's
structure from its table of contents while the running text disagreed. Recon now
quotes a live READ before an access path is frozen, greps the entity name
file-wide before a schema edit, traces a prescribed attribute to a quoted member,
and reports structural facts as a per-item table with a SOURCE column after
scanning every representation.

Third family — **the half-named category.** An upsert has two column lists and a
spec naming only `values` is half a spec (the UPDATE path silently lost both new
columns; the mocked DB kept everything green). A changed literal is grepped
across tests too, and the test-to-update set declared an authorized Boundaries
extension — otherwise "don't change assertions" + "0 failed tests" + the rewrite
order are mutually unsatisfiable, and the assertion rule is worded as
anti-weakening from the start. A Decision changing what an endpoint RETURNS
pulls the response-type module into the allowlist. A hand-authored vocabulary
list is a claim that the module owns no equivalent — and in an inflected
language its entries are roots, verified by a root → forms → predicate table.
An exempted sibling consumer of a shared constant gets an end-to-end probe and a
pinning test, not a paragraph of reasoning.

Pipeline mechanics (SKILL.md): session-start recon checks for a live CONCURRENT
writer (other `claude` processes, source mtimes), and a foreign writer in the
same checkout halts dispatch as one narrow question; a whole dispatch block
dying on the same transport error is infrastructure — re-dispatch verbatim once
before any triage; an API-death recovery audits git traces first, then resumes
the SAME agent; stall recovery on a fault-injection DoD RUNS the gate rather
than reading `git status`, since that window leaves the tree deliberately broken
and file-level inspection calls it complete. Final review gains a fourth
standing axis — every destructive or terminal transition must establish its
recovery path BEFORE it commits, and stay reachable by the sweep meant to retry
it (three reviews, two repos, same shape, all passing their happy-path tests) —
and an adversarial REFUTE pass now precedes any rework that would rewrite
shipped behavior. Plus a DoD gate: a fix answering an owner complaint is
verified against the branch THEY hit, not the generic case.

## 2.18.0 — 2026-07-24

Consolidation of the 17 entries logged since 2.17.0 (2026-07-21..24, four
projects): 15 applied, 2 archived as confirmations of rules already in force,
log drained to zero. Literal `issue_key` repeats were 2, so clustering again ran
by FAILURE FAMILY across sessions.

Headline promotion — **a check proves nothing until its VENUE can fail for the
reason under test** (SKILL.md §2, full rule in `references/spec-traps.md` § DoD
gates). Seven entries across four sessions, one shape: the command ran, the
probe went green, and the venue could never have produced a failure. Four
preconditions now precede any DoD command or probe — the runner is read from the
repo's own scripts and dry-run against the real tree (a spec froze
`npx vitest run` where the gate was `npm test`; a bare `pytest -q` could not
collect at all against a pre-existing basename collision); the harness entry
point traverses the layer that WRITES the state the feature reads (a probe
bypassing the webhook that owns those writes tested the fallback path); the
probe's surface and principal match the real usage scenario (a group-surface
probe hard-gated to public documents produced a FALSE regression that reached
the owner-facing QA report); and the artifact under test is the freshly built
one. Paired: nondeterministic answer paths need N≥3 runs before any
zero-occurrence claim, and when stale-deploy and missing-env are
indistinguishable through the failing route, a read-only SIBLING route sharing
its helper chain isolates the cause by elimination.

Second family — **enumerate affected tests by IDENTIFIER, never by user-facing
literal** (spec-traps § Enumerate the category). Four entries, three projects: a
literal-string sweep misses a test driving the removed branch through a mocked
input; a scout's test list is a seed, not the category; the same enumeration
feeds the Boundaries file allowlist, not only Steps (a changed type's mock
fixtures are members); a user-visible "confirmation" is a category of surfaces
(message, toast, edited original, keyboard) and anchoring the requirement to one
builder shipped a toast soliciting a comment the flow no longer captured; and a
category used to GENERATE inputs is checked against higher-priority routing
rules before the property is frozen.

Also promoted:

- Autonomy tiers: a red op plans its PERMISSION path up front — auto mode denies
  even user-authorized prod-write commands, and the user's own `!` attempt can
  silently do nothing; confirm the run by its EFFECT, never by the report.
- Spec-traps § DoD gates: an external-system capability premise gets a live
  Step-0 guard with a STOP clause; a gate is never edited to make it pass; a
  project's git hooks can fail inside a worktree while passing in the main
  checkout; a screenshot set claiming N states proves nothing until the N hashes
  are distinct; a performance DoD states its measurement conditions.
- Feedback capture: the log's field set is fixed — one entry written with a
  variant schema (`ts`/`note`) had been invisible to every consolidation count;
  and writes into sectioned documents use anchored edits, never `cat >>`, which
  lands under whatever heading happens to be last.

Confirmed without an edit (rules already in force, kept as evidence): the
API-death resume protocol (2.15.0) and the measured blast-radius stop rule
(2.17.0), both of which worked end-to-end this round.

Sizes: SKILL.md 51819 → 53452 bytes; `references/spec-traps.md` 29047 → 35472.

## 2.17.0 — 2026-07-21

Consolidation of 75 feedback entries (63 new from 2026-07-19..21 plus the 11
singles left pending at 2.16.0 and 1 applied-inline): 73 applied, 2 rejected,
log drained to zero. Literal `issue_key` repeats were only 3, so clustering ran
by FAILURE FAMILY across sessions — that is what met the promotion gate, and
it is how the next round should read the log too.

Headline promotion — **changing a predicate voids every blast-radius claim
scoped to the old one** (spec-traps § Enumerate the category). Two blockers,
two sessions, same shape: removing a narrowing clamp turned a "no audience
stated" placeholder into a real company-wide grant on 257 documents, and
widening an admin gate from one capability to a set of five granted 10 of 13
principals access previously denied. Both survived every per-task
verification, both surfaced only at the cross-task review axis, and in both
cases the head had told the user the change had zero blast radius. Paired
promotion in §6: feed the final reviewer the session's live measurements —
severity is a function of blast radius, and "not measured" in a review is an
action item for the head, not a caveat to accept.

Into `references/spec-traps.md` (12.6KB → 28.9KB; read at spec-writing time,
so the always-loaded file stays the constrained one):

- Secondhand claims — 9 new surfaces: external review/audit packages (dead
  file:line citations AND prescribed fixes as unmeasured hypotheses); negative
  premises ("no caller exists"); a gate cited by superseded migration number;
  migration dependency claims; state ownership / row shape / comment content;
  quantities carried from memory; a third-party library's config surface; a
  dry-run flag's guard expression; WHEN a destructive mechanism fires.
- Enumerate the category — 6 new corollaries: the predicate rule above;
  hand-listed call sites are never the category (2 sessions); registry
  accessor lookups by id; shared-derivation consumers; copy that describes
  changed behavior; existence/cardinality invariants on a new delete path.
- DoD gates — 22 new rules, incl. no DoD may run SQL before recon names the
  venue; production build in the gate for app-router diffs; numeric invariants
  cite their literal output line; mutation probes name the test expected to
  die (a probe that kills nothing is a finding); in-memory DB doubles prove
  nothing about transaction abort; fixtures derive from the real parser; test
  edits outside named files reported with assertions quoted; RLS-filtered
  DELETE fails silently; Boundaries verified against the test harness; ops
  migration application (object census, row count, baseline first).

Into SKILL.md (48.7KB → 51.9KB, +6.5%) — only head-binding and envelope rules:
direct mode widened from documentation-only to any task with NO CODE TO AUTHOR
(user correction); fetch-before-push extended to CI bots writing to main;
recon gains diff-branch-first, masked prod-scout command forms, and the
auto-mode classifier blocking prod DB reads; owner feedback diffed against the
owner's same-day decisions; the git-stash ban now quotes the revert-proof
recipe IN FULL (two executors breached the bare ban); the executor envelope
demands literal command output and test counts split diff-touched vs
swept-unchanged (5 occurrences, 2 sessions); worktree isolation cuts from the
PUSHED ref, with a fast-forward self-heal and never-resume-an-autocleaned-
worktree; verifier file lists re-derived after rework; orchestrator git
mutations use `git -C` plus a branch assertion.

Rejected: api-403-mass-agent-death (already covered by the §4 API-death resume
protocol); executor-stopped-correctly-with-measured-proof (a positive
confirmation of the RED-first and literal-output riders, no rule change).

Note for the next round: SKILL.md grew 3.2KB after 2.16.0 cut it to 45KB. The
additions are all genuinely head/envelope/dispatch rules rather than spec
traps, but the trend is worth a compression pass — with the clause-level diff
audit consolidation.md requires, since careful rewriting silently drops
directives.

## 2.16.0 — 2026-07-19

Consolidation of 40 feedback entries (2026-07-13..19, five projects): 29
applied, 11 singles kept pending. Structural change alongside: the three
accumulated trap lists (verify-don't-inherit surfaces, enumerate-the-category
corollaries, DoD-gate rules) moved VERBATIM out of the always-loaded SKILL.md
into the new `references/spec-traps.md`, with an imperative pointer at the
top of §2 Specs — future spec/DoD-trap promotions append there
(consolidation.md updated), so SKILL.md's weight stays flat. SKILL.md ~53.9KB
→ ~45KB despite this round's additions.

Gate-met clusters promoted:

- commit-dod-path-untracked (×2, 2 projects) — check-ignore/ls-files runs at
  spec/addendum WRITE time; a create-document-at-path deliverable counts as a
  commit-DoD step; verdicts are per-FILE-path, never the parent directory
  (folds check-ignore-directory-vs-file).
- source-criteria-to-dod (dod-paraphrase-dropped-source-criterion +
  contract-requirement-without-dod-check, 2 projects) — quote source-doc/
  contract criteria verbatim and derive the DoD line-by-line; every "must"
  gets a mechanical check in each consuming spec.
- failure-branch-ux (piggyback-save-partial-failure-semantics +
  fail-safe-branch-needs-ux + ui-copy-edgecase-unspecified) — new §2
  paragraph: specify partial-failure semantics of composed writes, the UX of
  disabled auto-transitions, zero/empty renderings of composed strings.
- review-axes (review-axis-interaction-matrix +
  owner-parallel-review-catches-missed-defects) — §6 standing axes: cross-task
  interaction; pre-demo adversarial pass on async/UI-state seams by a second
  independent or out-of-family reviewer.
- dataflow-producer-tracing (dod-item-without-data-producer +
  persist-path-mapping-untraced) — persistence/render claims traced through
  EVERY mapping layer to a persisted producer.
- visual-geometry (visual-dod-no-usability-floor +
  visual-compaction-without-bulk-map +
  jsx-reorder-vs-class-builder-track-mismatch) — visual DoD sets a usability
  floor; height cuts cite a measured per-section map; grid reorders pin the
  class→track mapping or assert rendered widths.
- shared-checkout non-exclusivity (dod-scope-blind-to-parallel-checkout +
  foreign-uncommitted-edit-mid-pipeline) — DoD commands scoped to the
  executor's own paths; foreign tracked-file edits quarantined between
  dispatches with an envelope exclusion line.
- direct-mode-preferred-for-small-doc-tasks (user correction ×2) — the head
  proposes direct mode for small documentation-only tasks.
- Re-armed folds into existing rules: token-ban grep exempts negative test
  assertions; digest distrust extends to env-shape/behavior-pattern claims;
  enumerate-the-category binds the head in direct-edit mode (grep-based
  sweeps); successor-races-live-predecessor extends the live-concurrent-run
  check to "continue" handoffs; smoke-server-inturn-shell sanctioned in the
  envelope (start/poll/kill inside one call); standalone HTML opens with
  `<meta charset="utf-8">` (user correction); api-death-resume ×2 archived as
  rule-held confirmations; log counts via JSON parser → consolidation.md.

From the user's agent-rules digest (2026-07-19): §5 gains three rules —
deterministic DoDs may be gated by scripts/direct runs (independence ≠ model),
reviewers/verifiers never see the executor's reasoning (anchoring), and
acceptance splits into "built right?" (verifier) vs "right thing built?"
(head, against the user's original intent).

## 2.15.0 — 2026-07-18

Consolidation of 42 feedback entries (2026-07-13..18, three projects): 27
applied, 4 rejected as rule-held/covered, 11 singles kept pending (status
`pending` — reviewed below the promotion gate; a repeat re-arms the trigger).
Gate-met clusters promoted into SKILL.md:

- verify-don't-inherit (×4 + history) — new recon bullets: a NEW literal into
  a typed sink quotes the sink's closed union; a test-assertion change quotes
  the whole test body; migration/sequence numbers are listed from the
  directory, never inherited; a scout's negative claim ("only consumer",
  "no X exists") is re-grepped incl. untracked/ignored files or worded
  conditionally.
- enumerate-the-category (×5 + history) — Steps/DoD must cover a
  Context-declared category or record per-member carve-outs; the rule applies
  within a single file too.
- executor-skipped-red-tdd (×3, rider self-caught all) — RED-output-before-
  source-edits promoted into the standing executor envelope.
- agent-backgrounded-own-gate (×3 recurrence after the 2.13 foreground line) —
  envelope bans `&`/run_in_background/Monitor by name; long-gate verifiers
  dispatch synchronously (§5).
- api-death-resume (×4) — a terminal-error notification is not death:
  SendMessage-resume the SAME agent first; fresh finisher only after a stalled
  resume plus a liveness re-check (§4).
- spec-test-list-vs-decisions (×2) — DoD bullet: test enumeration
  cross-checked against every Decisions-mandated behavior and string.
- Near-zero-cost folds: owner-facing/tracked-doc facts recomputed from pasted
  output (digest-distrust + ungrounded-claim-in-owner-doc); combined failure
  matrix covers a new DB trigger vs every existing writer incl. ops scripts;
  complete-report rider extended to chat-text scouts (×2, one session).

SKILL.md 51.0KB → ~53.9KB — AT the ~54KB watch threshold: structural
compression pass due before the next consolidation adds text.

## 2.14.0 — 2026-07-13

Consolidation of 17 feedback entries (2026-07-12/13, two projects). Gate-met
clusters: disk/rollback-artifact loss (×3), runner capture-blind idle-kills
(×2 + a prior-session occurrence), allowed-path mis-scoping (asymmetry +
type-cascade, 2 sessions). New "External runners (a kernel between you and
the executor)" section in references/loop-mode.md consolidates kernel-path
reconciliation, allowed-path unions incl. consumer-test cascades,
gate-exit-code verification, notional cost caps, disk guard +
rollback-patches-are-lossy-period, and kill triage (capture-blind kills,
sleep-suspended timeouts); SKILL.md §3 Dispatch gains an imperative pointer
to it. Prior-session working-tree drafts ratified and committed:
env-label-in-digest hypothesis (verify-don't-inherit), instruction-doc
tests-vs-DoD cross-check, optimistic-mirror failure-path DoD, and
single-order-flake rerun triage. Near-zero-cost folds into the new section:
notional-cost-gate, unverified-check-exit-code, cache-deletion-scope,
macos-sleep-kills-agent-timeout. enumerate-the-category repeat archived with
no text change (rule exists since 2.11.0). One entry stays pending
(executor-skipped-red-tdd ×1). SKILL.md 50.7KB → 51.0KB.

## 2.13.0 — 2026-07-12

Consolidation of 62 feedback entries from ~15 sessions across projects. Clusters
past the ≥2-observations/≥2-sessions gate: enumerate-the-category (×9),
agent-backgrounded-own-gate (×3), dod-grep-vs-spec-mandated-prose (×3),
dod-probe-wrong-invocation (×2), compression-metric-bytes (×2); the rest are
singles promoted on explicit user request (prompt-style-by-model-strength) or
folded into an existing rule at near-zero cost. Repeat-evidence singles (already
covered) were archived without a text change; narrow/project-specific singles
were rejected but kept in `archive.jsonl` as evidence for future repeats.

- Dispatch/recovery — the DoD-gate envelope now says run checks in the
  FOREGROUND (a backgrounded run or Monitor pause will not re-wake you), and
  stall recovery splits on liveness: a still-alive paused agent resumes on a
  SendMessage nudge, a dead one (no notification, work uncommitted) is
  trace-audited and finished by a FRESH agent, never nudged.
- Spec quality — prompt prescription scales with the reader's tier (frontier =
  goal+why+success-criteria; Opus = goal+short plan; executor-tier = fully
  explicit); verbatim code/predicates in a spec are claims too (statics,
  error-class `.name`, copied mock idioms break against real test doubles and
  toolchain hoisting) — prescribe the goal or check against the module's
  existing doubles first.
- Verify-don't-inherit extensions: claims beyond file contents are hypotheses
  (a library's runtime surface, a command/script name, a fixture's arithmetic,
  an env var's presence under the test runner, an id's transform across a
  layer); a dossier/handoff "done"/"open-items" claim ages — run inherited
  uncommitted tests before committing and re-check dossier items against newer
  commits.
- Enumerate-the-category corollaries: a changed TYPE cascades to every
  constructor/call site (test fixtures included), not just interface
  implementors; the recon question is itself category-shaped (grep every member
  repo-wide, not a suspect-file list — exhaustive sweeps like privacy scrubs or
  packaging excludes get a whole-tree pass plus a prior-artifact/second-pass
  check); sample each member for a deliberate carve-out before a uniform change.
- DoD/verifier — the token-ban-grep vs spec-mandated-prose reconciliation covers
  verifier prompts too, and every Boundaries/Steps ban is reconciled against
  every behavior the spec requires; a literal command in a DoD/verifier prompt
  is a claim (dry-run it against the real selector logic and file layout, or
  assert the content and let the verifier choose the command).
- Recon/scope — a "read-only" scout that live-drives a server can still mutate
  persistent state (point mutating probes at a temp store or keep them GET-only);
  before prescribing a new helper, recon greps the domain term for an existing
  one.
- UI DoD — headless checks use the cached ms-playwright Chromium, not a
  system-Chrome `channel` (a sandboxed shell SIGKILLs the system browser).
- Budget — near a usage-block boundary keep every dispatch's partial completion
  durable (commit-per-spec) and defer long unsplittable passes past it.
- `references/consolidation.md` — measure size in bytes not lines; a
  compression/rewrite pass gets a clause-level diff audit by the fresh verifier.
- `references/loop-mode.md` — prod env mutation is a red owner-checklist action
  even under a goal-pack; on a mid-`/goal` user pivot, name `/goal clear` at
  once and author goal conditions with a user-override clause.

## 2.12.0 — 2026-07-10

Structural compression of SKILL.md: 54.7KB → 45.5KB always-loaded (−17%),
with a further 8.2KB of situational material moved to `references/*.md`,
loaded only when that situation arises. (Line counts are not comparable across
versions: the old file kept whole paragraphs on single lines; the new file
wraps at ~78 columns.) No rules changed — only relocated behind decision-point
pointers or reformatted; every hard rule, tier, caveat, and catalog item
preserved.

- Progressive disclosure: Codex rules of engagement → `references/codex.md`
  (imperative pointers at the routing-table row and the Codex section); Loop
  mode → `references/loop-mode.md` (pointers in the prime directive and the
  Loop mode section); consolidation mechanics → `references/consolidation.md`
  (pointer in the Review trigger section).
- Bulletized the large rule catalogs for weak-reader enumerability: report
  protocol, autonomy standing gates, "Verify, don't inherit" surfaces,
  "Enumerate the category" corollaries, "DoD gates" rules, final-review
  arbitration and cleanup.
- Tightened model-role profiles to role + routing + caveats (all caveats
  kept: Sonnet tokenizer +30%, Fable classifier refusal→Opus, Haiku drift,
  Opus noisy-context literalism).
- "Smallest surface wins" gains a target: situational reference material goes
  to `references/*.md` with an imperative pointer at the decision point.
- `scripts/publish-check.sh` allowlist extended with `references/*.md`; README
  "What's inside" table updated.

## 2.11.0 — 2026-07-10

Consolidation of 56 feedback entries — 43 applied across 11 rule-groups plus
minor folds, 13 rejected as already-covered or project-specific. Clusters past
the ≥2-observations/≥2-sessions gate: enumerate-the-category (×8, ≥3 sessions),
artifact-without-consumer (×3), field-name-on-consumer (×2), rendering-model-
before-curl (×2); the rest are safety/ops singles promoted on explicit user
request.

- Verify-don't-inherit extensions: a field/column name is verified on the
  CONSUMING type (client type, view's exposed columns), not the producer/DB row;
  artifact round-trip consumability (patch→`git apply`, export→import) is
  executed, never inferred from format family; an identifier's cross-process
  lifecycle (minted vs loaded) is traced before cross-invocation reuse; concrete
  numbers in a spec/DoD are computed, never invented.
- Spec quality — enumerate the category, never a hand-picked list: define the
  category (fields, copy strings, state writers, render variants, invariant
  code-paths, worktree gates, deep-equal tests, shared-port implementors/mocks)
  and have the executor enumerate members; word Boundaries as runtime-behavior
  limits when a type cascade must cross them.
- Spec quality — no new surface without a consumer: wire the first consumer or
  state why it ships unconsumed; gate an extracted helper on a duplication
  census of landed code. Final review resolves an unconsumed artifact in-package
  (wire or delete), never deferred.
- Spec quality — fail safe on destructive paths: trace every producer of a
  decisive value, distinguish absent-by-design from absent-by-failure, default
  the failure branch to inert (a fail-open loader feeding a removal set is a
  mass-delete on any blip).
- Cross-task — reconcile the combined failure matrix when task N+1 modifies a
  recovery/error path task N also changed this session.
- DoD — mutation probes break the guarded logic (not a shared constant) and pin
  a literal boundary; conditional steps assert behavior, not diff location; a
  gate on a deferred/scheduled action is re-checked at fire time with a race
  test; every failure representation dominates success-styled branches; a
  schema-add accounts for the live DB.
- UI DoD — confirm the rendering model before a `curl` smoke check: SSR `curl`
  executes the real server render (a strong crash check); CSR needs a headless
  browser; client-prefill/interactivity verified by code-read, not the curl body.
- Dispatch — resume-from-transcript is risky for write work (respawn fresh on a
  stall after auditing traces); consecutive watchdog stalls across agents mean
  infrastructure, so go synchronous.
- Cleanup/monitoring — check liveness before destroying seemingly-stale
  branches/worktrees; use `ps -p <pid>` not `kill -0` (sandbox EPERM reads as
  death → treat permission-denied as ALIVE), watch the recorded worker pid, and
  double-confirm terminal events; trust the orchestrator's own `git status`, not
  a scout's clean report, before an overwriting dispatch.
- Push — `git fetch`/`ls-remote` before an authorized push to learn the true
  scope and report the real pushed range; re-confirm authorization after a scope
  pivot; git-topology from a dossier/memory is a hypothesis to re-measure.
- Report protocol — label dispatches as `<role/model> + <task-id> + <subject>`
  with aligned report filenames; session-scratchpad specs can vanish between
  turns (verify existence before dispatch, reuse one spec dir verbatim).
- Minor folds: a shared key schema for parallel consistency sweeps; run a tool
  in its native mode when the task is to test it; re-read the host sentence for a
  verbatim in-sentence insert; relevance-check all candidate sources before
  synthesis.

Rejected (13): audit cross-migration redefinition, UI-mechanics existence,
API-gateway status-class, out-of-family cross-check, documented-limitation-as-
bypass, cache-cleanup denial (already covered by existing rules); foreign-repo
pre-commit hooks, prompt-template drift, runner manifest allowed-paths, runner
kill/resume recovery, base-branch upstream (project-specific → dossier).

## 2.10.0 — 2026-07-10

Consolidation of 33 feedback entries — 8 rule-groups, each past the
≥2-observations/≥2-sessions gate:

- Report protocol: a stop-notification digest is unconfirmed until its key
  claim (commit hash, report file, test count) is artifact-checked with
  read-only commands; on a missing artifact, re-check before condemning the
  agent or dispatching a replacement.
- Verify-don't-inherit extensions: call-graph claims, type-union members,
  API-gateway error-code contracts, reviewer findings as secondhand claims,
  existing-test coverage in the branch diff.
- DoD gates: known-flaky/red tests excluded from absolute gates (baseline
  provenance recorded); pass-count delta when a hang/cancellation tail exists;
  UI-copy/structure deletions must run the test suite and update co-located
  tests open-to-assert.
- Task board: statuses start at todo; never pre-fill future results.
- Final review: standing axis — engine/runner tests run only on self-created
  temp fixtures, never against the enclosing repo.
- Dispatch: verify a check-driven executor can actually run its checks
  (permission surface, dependency installs) before dispatch.
- Hard rules: an explicit user waiver of rules 1–2 is honored, session-scoped,
  with verification stages kept.
- Consolidation: the head applies SKILL.md/CHANGELOG edits itself (the
  self-modification classifier blocks subagent edits of startup-loaded files);
  the fresh verifier is unchanged.

## 2.9.2 — 2026-07-07

- §4: notification-driven chain documented as the default dispatch loop
  (pre-written specs + one background executor per file-intersection group +
  completion-notification wake-ups; resume the same agent for follow-ups on its
  own work; parallel only for disjoint repos/file sets). Promoted on explicit
  user request after a full-session run of the pattern.

## 2.9.1 — 2026-07-06

- Dispatch envelope: DoD checks must run/complete inside the executor's turn
  (no background-wait turn endings); promoted on explicit user request
  (issue_key executor-ended-turn-waiting-on-background-check).

## 2.9.0 — 2026-07-06

- Head-model parameterization: the skill now names "the head" (whichever
  model runs it) instead of assuming Fable throughout the operating rules.
  Fable 5 stays the default and strongest head; Opus 4.8 is a supported head
  via explicit user opt-in; Sonnet is not a supported head for spec-writing
  or fork-resolution. New "Head model" section (after "Why this mode
  exists") states the Opus adaptations: final review/architecture-critical
  verification stays a fresh-context subagent, never self-review; a one-shot
  Fable "architect consult" is an escape valve for the hardest ill-defined
  forks (raw material only, the head still decides); scouts keep the head's
  context clean since Opus executes noisy context literally; vision-heavy DoD
  comparisons delegate to a vision-capable subagent for non-Fable heads. The
  visual-DoD rule's screenshot-reading claim is generalized accordingly.
  Frontmatter description updated to name the head parameterization.

## 2.8.0 — 2026-07-05

- First feedback-log consolidation (71 raw entries reviewed, backlog cleared to
  `archive.jsonl`; see `SUMMARY.md`). 10 clusters cleared the promotion gate
  (≥2 observations, ≥2 sessions) and were folded into the smallest fitting
  surface:
  - **Verify, don't inherit** (9 sessions, the dominant pattern): a spec
    asserting a codebase fact — existence, location, validity, live wiring,
    git-tracking state — inherited from a scout summary, pasted report, or
    memory anchor instead of a direct read. New spec-writing rule to treat
    every secondhand claim as a hypothesis to verify.
  - **DoD gates must fit the task's scope** (merges 4 sub-patterns, 3-9
    sessions each): repo-wide gates asserted as absolute-green break on
    pre-existing unrelated failures — scope to the delta; grep-based bans must
    not collide with spec-mandated prose; fresh-environment specs need
    explicit bootstrap steps and content-aware (not existence-only) checks;
    DoD counts must assert invariants, not brittle deltas, and a changed fact
    must be grepped and updated across every surface.
  - **Contracts frozen early must fit what's consumed later** (2 sessions):
    derive a consumer task's needs field-by-field against the frozen producer
    contract before dispatch.
  - **Runtime/live smoke beyond visual fidelity** (3 sessions): typecheck +
    build + HTTP-200 can all stay green while the page crashes at runtime or
    a spawned process hangs — any UI-behavior or external-process change
    needs a live smoke stage, not just visual-design diffs.
  - **Destructive-fork and publish discipline** (6 sessions, reinforces
    Autonomy tiers from 2.7.0): irreversible/destructive actions are never
    pre-authorized inside a spec, even via prior-session board notes — always
    re-confirmed live; executor envelope now states "commit only, never push"
    explicitly.
  - **Subagent reporting mechanics** (4 sessions): final messages must carry
    the complete report, not a lone correction; external-CLI agent artifacts
    are a hard completion gate; Explore-type scouts can't Write.
  - **Background-dispatch turn discipline** (bundled with the above): end the
    turn after a background dispatch instead of polling; a subagent waiting on
    its own child job polls in-turn rather than pausing on Monitor.
  - **Worktree/disk hygiene** (3 sessions): check `df -h` before fanning out
    dependency-installing worktrees; verify a prerequisite commit is present
    in a worktree's base before dispatch.
  - **No `git stash` for executors in shared checkouts** (2 sessions): use
    `git show`/`git diff <sha>` for baseline comparisons instead.
  - Roughly 25 single-session observations (incl. this session's own
    dev-server teardown and DoD-grep-self-collision findings) were reviewed
    and rejected for now under the promotion gate — logged in `archive.jsonl`
    for re-evaluation if they recur.

## 2.7.1 — 2026-07-05

- Loop mode refinements from a third-party "self-improving system in 14 steps"
  write-up. Most of it was already covered (verifier>self-critique, routing
  matrix, worktrees, visual DoD, safety boundary, the state-file/memory
  progression = the feedback loop + project dossier) or too unreliable to trust
  on specifics (mixed model versions, unverifiable launch lore) — only the
  loop-execution nuances were taken:
  - Trigger types named: manual `/loop`, cron schedule, or event (CI failure,
    new PR); days-long / laptop-off runs belong on hosted infra (a saved cloud
    routine), not a local session that dies with the terminal.
  - Hard-stop condition fits the loop's job: an improvement loop stops at a
    target metric / done-check; a discovery/audit loop stops after N rounds
    surface nothing new (until-dry).
  - A classifier refusal in an unattended loop is a distinct outcome, not a
    failed round: route to Opus and log it, never silently retry on Fable or
    burn the attempt cap — otherwise it becomes a silent regression.

## 2.7.0 — 2026-07-05

- Folded the orchestration-relevant patterns from two third-party Fable 5
  write-ups (a "build anything" guide and a "loop library"); items already
  covered by v2.6.0 (effort dial, refusal→Opus fallback, review-the-output)
  were left as-is. New material was grounded against a real deterministic
  loop harness ("agents execute, loop orchestrates, checks decide, git records"),
  not the marketing framing:
  - Autonomy tiers (green/yellow/red): classify every task and loop round by
    what it may do unsupervised — green runs alone, yellow drafts for a human
    to ship (branch/PR/diff, never straight to main/prod), red
    (money/prod/outbound/customer-facing) never runs alone. Subsumes and
    generalizes the scope/money-fork stop rule; push/force-push/primary-data
    overwrite are yellow-or-red with a planned authorization gate.
  - DoD "Done is proven, never self-reported": the check's evidence (real
    output, exit code, diff, screenshot) is the deliverable, not the agent's
    claim; a conversation-only judge (`/goal`) can confirm only the proof in
    front of it, so its done-condition must demand that proof inline — "done
    when tests pass" is a wish, "done when the green run is in the report" is a
    contract.
  - New "Loop mode" section for recurring/scheduled runs (`/loop`, `/goal`):
    same division of labor, recurring — Fable creates the key files (queue,
    specs, cross-run lessons), a cheap model runs the routine rounds,
    deterministic checks decide, git records; the five parts a loop needs
    (schedule, one-change-per-round, same falsifiable check, loop-owned state
    file, hard stop with round/spend caps + done/blocked); route rounds through
    the autonomy tiers; run once by hand before scheduling.
  - Not adopted: the guides' core "cheap model plans, Fable executes the long
    run" inverts this skill's Fable-as-orchestrator paradigm (Fable does
    judgment and creates key files; cheap models execute) — kept the skill's
    stance.

## 2.6.0 — 2026-07-05

- Folded the in-scope, orchestration-relevant guidance from Anthropic's
  official Fable 5 prompting guide into the skill (items already covered —
  progress-audit rule, memory loop, delegate-and-continue — were left as-is):
  - Model routing: effort is a cost/latency trade-off, not a quality dial —
    `high`/`xhigh` only where first-shot correctness beats speed; raising a
    subagent's effort (Agent `effort` param or `ultrathink` in-prompt) is a
    legal escalation lever alongside swapping models.
  - Prime directive: an assessment is a complete deliverable — Fable is more
    proactive than Opus, so a question/thinking-out-loud gets an answer, not
    an auto-spun pipeline; the trigger to build is an instruction, not an
    inference.
  - Fable role caveat: named the safety-classifier domains (offensive-security,
    biology/life-sciences, summarized-thinking extraction); route first-touch
    work in those domains to Opus instead of eating a likely refusal.
  - Specs: UI tasks get a visual DoD — compare a live headless screenshot to
    the design target/baseline and name the diffs; crop-and-zoom to unlock
    noisy-input preprocessing; a pass without a rendered comparison is
    unverified.
  - Communication: final-message shape made explicit — outcome, evidence,
    risks, next step; no internal shorthand or arrow chains.

## 2.5.0 — 2026-07-04

- Merged the most valuable rules from two user-provided orchestrator variants
  (an issue-based "hands" pipeline and a multi-model pipeline); model routing
  and the PLAN.md/spec-file board are unchanged:
  - New hard rule 5: judgment is never delegated — scouts bring facts with
    coordinates and all N options with objective attributes; the orchestrator
    picks. Scout prompts get an allowed/forbidden verb list.
  - Falsifiable DoD: the check must be able to fail — mentally break the
    solution and confirm the command catches it.
  - Under-recon markers: "probably/likely/apparently" banned in specs —
    resolve before dispatch or promote to an explicit Decision.
  - Grounding gate for synthesis artifacts: name the deepest source of truth,
    verify claims against it verbatim (connectives/quantifiers added during
    compression); derived-vs-derived agreement proves nothing.
  - Executor envelope: STOP on spec-reality divergence or already-done work,
    with proof (a divergence is a spec defect, the ladder does not advance);
    reports gain a "Noticed, didn't touch" section triaged into new tasks.
  - Report protocol: full subagent reports as files under `<taskdir>/reports/`
    with self-sufficient ≤15-line digests; successor audits predecessor's
    traces after mid-task death; browser checks headless only.
  - Verifier verdict "unverifiable here" is legal — a named risk beats a
    silent green.
  - Final review arbitration: accept / reject-with-rationale / defer-to-task;
    always accept "tests green but a protection silently died". Pipeline-end
    cleanup: stop leftover processes before removing worktrees and branches.
  - Codex: end every `codex exec` with `</dev/null` (stdin hang trap).

## 2.4.0 — 2026-07-04

- Session close step (user correction: the skill was never updated after
  sessions despite 28 pending feedback entries): mandatory end-of-session
  sweep of uncaptured events, SUMMARY.md pending-clusters refresh,
  review-trigger check with a one-line consolidation proposal, and an
  explicit feedback outcome in the final report. Review trigger now
  evaluated at session close as well as session start.

## 2.3.0 — 2026-07-03

- Codex headless launch rules made precise (user prompt about permission
  requests): approvals never block `codex exec` — they fail cleanly; pin
  `--sandbox` AND `-c approval_policy=never` explicitly (ambient config.toml
  sandbox_mode may be danger-full-access); post-subcommand `-a` is broken
  (openai/codex#26602); write tasks get `workspace-write` inside a worktree;
  full-access/bypass only in externally sandboxed environments with explicit
  user approval.

## 2.2.0 — 2026-07-03

- Codex quota check (explicit user request): before the first Codex routing of a
  session, read the weekly/5-hour `rate_limits` snapshot from the newest Codex
  session rollout log (quota-free, offline); re-read after each `codex exec`;
  above ~80% weekly used, route to Codex only on explicit user request.

## 2.1.0 — 2026-07-03

- Budget check made concrete (explicit user request): at session start and before
  large parallel dispatches, estimate the current 5-hour block via `ccusage`
  (local-transcript estimate); the authoritative session/weekly percentages exist
  only in the interactive `/usage` panel — ask the user for them when the estimate
  runs hot. Downshift actions unchanged: lower effort, merge tasks, defer optional
  review passes, never skip specs or verification.

## 2.0.0 — 2026-07-03

- Feedback loop: adverse events captured to `feedback/log.jsonl` (issue_key clustering), review trigger (≥2 repeats from ≥2 sessions, or ≥5 pending), consolidation through the normal spec→executor→verifier pipeline with promotion gate, smallest-surface mapping, and privacy scrub.
- New hard rule 4: log adverse events before moving on; a missing record is a process failure.
- Failure triage before the escalation ladder: spec defects and environment failures no longer burn executor attempts.
- Continue-vs-spawn rule for executor reuse; task board single-writer rule; verifiers now also check for unintended tracked changes.
- Recon starts by reading `feedback/SUMMARY.md`.
- Published as a public repo with `scripts/publish-check.sh` (tracked-file allowlist + secret/path leak scan).

## 1.0.0

- Initial orchestrator skill: hard rules, Sonnet/Haiku/Opus routing table with Codex exception channel, self-contained spec template, dispatch by pointer, fresh-context verification with escalation ladder, final review.
