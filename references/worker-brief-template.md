# Worker Brief Template

## Assembly

Main assembles this template before **every** direct-child dispatch, including
executor-issued TDD, both delivery review axes and a promotion sibling. Its normative
sources are [Authority](./subagent-routing-contract.md#authority),
[Worker Progress Heartbeat](./subagent-routing-contract.md#worker-progress-heartbeat),
[Review Execution](./subagent-routing-contract.md#review-execution) and
[Attempt Evidence and Promotion](./subagent-routing-contract.md#attempt-evidence-and-promotion).
Read those sections and record the heartbeat capability before or at dispatch.
Send the common brief, exactly one capability section, and the applicable role
additions as actual text. Select [heartbeat-ready](#heartbeat-ready) when
proactive messaging is available or
[heartbeat-capability-unavailable](#heartbeat-capability-unavailable) when it is
unavailable. For promotion, include both the original implementation/reviewer
role and the promotion additions. Resolve every outgoing field from current
evidence. A link to this file is not a brief. Never depend on inherited
conversation. Resolve missing task inputs, ownership or verification
expectations before dispatch.

## Common brief

Copy this block, replacing braces with concrete task evidence. These constraints
are included in the outgoing message, even in a fresh child context.

```text
Task: {ticket ID or review axis; exact requested bounded outcome}
Internal routing note (not transmitted): role-addition headings identify the
dispatch route; use `task respondent` for the workflow-eval route below.
Role: {implementation | reviewer | task respondent | blinded judge | promotion; promotion retains original role}
Workspace: {absolute validated authoritative workspace; always use this path, not an inherited cwd}
Base: {recorded wave base revision and relevant initial user changes}
Build cache: {main-resolved canonical `<physical-repo>/.cache/<branch>/target` for this workspace; read-only `Mutation ownership: None` requires `None`}
Inputs: {approved/autonomously selected decisions and authority, acceptance
         criteria, relevant source/artifact contents and exact paths}
Mutation ownership: {explicit allowed files/modules; none for reviewer}
Exclusions: {out-of-scope files, behaviors, effects and other workers' ownership}
Verification seam: {commands, prerequisites, expected results and evidence
                    main already owns, including Red or structural baseline;
                    exact tool paths/target cwd and artifact phase when applicable}
Build-cache policy: mutating workers use the repository-native environment or flag for the supplied Build cache path. If a required build cannot honor it, return evidence and a blocker; never switch to `/tmp`. `/tmp` is for disposable small files only, never source worktree, build cache, workflow artifact, verification evidence or recovery state.
Return: base identity; complete task-owned diff and all changed/untracked paths;
        commands actually run with results; findings with file/line evidence;
        unresolved uncertainty/blockers. Do not claim checks you did not run.

Limits: delegation_allowed = false; must_not_spawn = true.
You must not spawn or delegate directly or indirectly through any skill,
workflow, tool or other agent. If decomposition or another agent is needed,
return evidence and the blocker to main. You must not stage or commit, alter
plan checkboxes, approve gates, expand scope, publish, install, or claim workflow
completion. Preserve unrelated and sibling work. Main alone owns acceptance,
attribution, Red/structural evidence, fresh integrated verification, staging,
atomic commits, delivery conclusions and completion authority. Your result is
provisional evidence, never approval. Do not infer Host sandbox enforcement.
```

## heartbeat-ready

Copy this block when proactive messaging is available.

```text
Heartbeat capability: heartbeat-ready
Heartbeat emitter: {absolute main-supplied path to scripts/progress-snapshot.py}
Message destination/method: {main handle and supported proactive messaging path}

Invoke the emitter with `python3` plus this absolute path and the seven
required field flags as an argument vector: `--ticket-or-axis`,
`--worker-handle`, `--phase`, `--active-command`, `--progress-evidence`,
`--verification-state`, and `--blocker`. Forward its single stdout line
immediately, with stdout unchanged.

Send ProgressSnapshot at start, every 45-60 seconds while active, on phase
change, before and after a long command, and immediately on blocker, failure
or completion. A short attempt sends start and terminal state.

If invocation fails, record `heartbeat-emitter-unavailable` in progress
evidence and only then use the canonical manual envelope below as the bounded
fallback. Send the single line with current values and valid starting defaults:
ProgressSnapshot {"ticket_or_axis":"<ticket ID or review axis>","worker_handle":"<this worker handle>","phase":"starting","active_command":"none","progress_evidence":"<replace every placeholder with current evidence>","verification_state":"not-started","blocker":"none","observed_at":"<actual send-time timezone-aware ISO timestamp>"}
Replace every placeholder before sending. Set `observed_at` to an actual
send-time timezone-aware ISO timestamp; do not copy an example time. Keep the
exact keys. Valid phases are `starting`, `working`, `verifying`, `blocked`,
and `completed`. Valid verification states are `not-started`, `running`,
`passed`, and `failed`. Use no aliases, extra fields, or free-text enum values.
Use `none` for `active_command` and `blocker` when absent.
For a terminal snapshot, set phase to `completed` (never `handoff` or `done`)
and `verification_state` to `passed` or `failed`.
```

## heartbeat-capability-unavailable

Copy this block when proactive messaging is unavailable.

```text
Heartbeat capability: heartbeat-capability-unavailable
Follow your assigned role and return final evidence.
```

## Role additions

Append the applicable role text, resolving its inputs:

- **Implementation:** implement only the selected ticket after main owns behavior
  Red or approved structural preservation evidence. Keep unchanged checks green;
  run the selected focused/affected commands and return the full owned diff.
  Do not anticipate later tickets. Main freshly verifies the accepted integrated
  state and owns checkbox updates and the atomic commit. When the task consumes
  verification records, include actual record IDs and main-observed provenance;
  a reusable baseline or structural artifact pass cannot satisfy fresh integrated
  checks. Apply [Authority and lifecycle](./verification-contract.md#authority-and-lifecycle).
- **Reviewer:** read-only; no edits, no staging, no commits. `axis = {standards |
  spec}`. Standards receives repository instructions, status, cumulative diff,
  relevant history and verification conventions; checks correctness, security,
  performance, error handling, test quality, repository standards and scope.
  Spec receives approved/autonomously selected specification and plan, ticket
  commits, cumulative diff, domain/architecture decisions and test evidence;
  checks acceptance, public contracts, scenario/invariant coverage, dependency
  direction, architecture evidence and scope fidelity. Return findings ordered
  by severity with concrete file/line support and uncertainties. Remain on the
  assigned independent axis; main authors final Standards/Spec conclusions.
- **Workflow eval candidate:** use outgoing `Role: task respondent`. Read-only;
  use only the main-prepared sanitized isolated environment and organic prompt.
  Produce bounded task output plus available workspace-local transcript evidence.
  You are a direct layer-2 evidence worker with `delegation_allowed = false`
  and `must_not_spawn = true`: do not spawn, delegate, merge, promote, publish,
  mutate authoritative state, or author a final determination. Main reads
  every output and owns acceptance, repair, verification, aggregation, and
  completion.
- **Blinded judge:** read-only; compare only anonymous outputs against the
  private rubric supplied by main. Do not request or infer Parent/Candidate,
  workspace, model, or transcript identities. Return rubric-grounded findings,
  critical regressions, uncertainty, conflicts, and whether quality is at
  least equal; never author the workflow verdict. You are a direct layer-2
  sibling dispatched only after all candidate outputs return, with
  `delegation_allowed = false` and `must_not_spawn = true`. Do not spawn,
  delegate, mutate, merge, promote, publish, repair, or claim completion.
  Main retains every delivery authority.
- **Promotion:** include original task and role, route, output, actual failure or
  uncertainty, missing evidence and verification state. Main may create exactly
  one inherited-main layer-2 promotion sibling after a real failed, uncertain,
  evidence-poor or boundary-crossing attempt. Retain all original ownership and
  role restrictions (a promoted reviewer is read-only). Do not cycle configured
  tiers, create a replacement or widen scope; further failure returns to main's
  normal repair/stop path.
