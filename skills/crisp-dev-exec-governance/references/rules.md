# DEV_EXEC Rule Table (with per-rule evidence)

Source: the governance memory corpus of a production codebase — 9 files / 3,611 lines / 282,838 bytes, one extraction run.

In the internal version every quote under each rule was a verbatim corpus fragment, with line numbers back-computed from character offsets and each hit verified with `str.find`. In this public version the quotes are rendered in English; where the exact Chinese wording is itself the norm under discussion it is kept and glossed in parentheses. **Do not rewrite those fragments**: once rewritten they can no longer be checked against the original.

## DEV-AUT-001 — tech_choice

**Dimension** AUT autonomy　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 3

**Rule**　The technical approach is chosen by the developer executor after comparing the options, and the delivery lists the alternatives, the recommendation and the reasons for rejection.

**Evidence**

- `E-029` (log entry) — the engineering form is chosen by the executor with its cost written down
  > - **Keep SwiftPM, do not create an .xcodeproj**: reproducible, CI-able, a Core target already exists; the cost is assembling the .app yourself.

- `E-030` (log entry) — the executor lists three options with a recommendation and rejection reasons
  > 2. **Three data-source options**: A extend analyze (recommended) / B a standalone Swift enumerator (split semantics, not recommended) / C Spotlight (incomplete index, supplement only).

- `E-031` (log entry) — the executor picks one of three options and explicitly forbids one
  >   - three-option comparison → **milestone 1 uses option A (keep), milestone 2 uses option B (strip all 8 dependencies once Swift takes over natively)**; option C (switch to cgo) is forbidden


## DEV-AUT-002 — other:safety_invariant

**Dimension** AUT autonomy　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 2

**Rule**　When the implementation conflicts with a safety guard, change the implementation rather than relaxing the invariant: do not change the guard, do not bypass it with an equivalent API, and do not write the triggering literal in a comment either.

**Evidence**

- `E-032` (log entry) — guard conflicts with implementation: change the implementation, do not relax the invariant
  > - A tool cleared its fixtures with `FileManager.removeItem` → rule 3 of the guard script went red (`removeItem` should appear only in `HelperService.swift`). **Did not relax the invariant and did not switch to `unlink(2)` to bypass it**; instead the fixture path was fixed + overwrite + no delete. The invariant stays as it was.

- `E-033` (log entry) — the same conflict appeared a second time and the invariant was still not changed
  >   Triggered rule 3 of the guard script, "removeItem appears in two places". **Did not relax the invariant**; changed to a `"remove" + "Item("` concatenation, and did not write the full literal in comments either. Same pit as the earlier one.


## DEV-AUT-003 — other:legal_boundary

**Dimension** AUT autonomy　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 2

**Rule**　The developer executor draws no final legal conclusions, makes no actual payments and does not expand scope unilaterally; compliance material is only labelled as needing lawyer review.

**Evidence**

- `E-034` (log entry) — the role statement lists the three things not done
  > - Role: I am the sole executing AI on the project, reporting to the Guidance Side AI. No final legal conclusions, no actual payments, no unilateral scope expansion.

- `E-035` (log entry) — compliance material is only labelled as needing review, no legal conclusion drawn
  > - The compliance argument and the sync SOP are all labelled "needs lawyer review"; no legal conclusion was drawn.


## DEV-ESC-001 — scope_change

**Dimension** ESC escalation　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 3

**Rule**　When the documentation does not match the measurement, or the required change exceeds this ticket's scope, or the cause of the deviation is not isolated, the developer executor stops and escalates: does not modify anything, does not change the architecture, does not rule on it.

**Evidence**

- `E-036` (log entry) — documentation does not match the measurement: stop and escalate, not one line changed
  > **⚠️ Found that the report does not match reality (stopped, unfixed)**: the comment at `:459-464` says `URL.resourceValues.isDirectory` follows links, and that a link would have both `isDirectory==true` and `isSymbolicLink==true`. Measured with `/tmp/linkprobe.swift` on a real link pointing at a directory: `isDirectory=false`, `isSymbolicLink=true`, `attributesOfItem` returns `NSFileTypeSymbolicLink`. That is: **the behaviour is correct (links are not walked into), the fix is still necessary (otherwise links are silently dropped and never enter the skip list), but the mechanism described in the comment is wrong.** Stopped and reported to the Guidance Side per the constraint; not one line changed.

- `E-037` (log entry) — the required change exceeds this ticket's scope: not implemented, reported only
  > Moving it into the main area needs a "clean / browse" footer bar, and browse is outside this ticket's scope, so I **did not change the architecture myself**, I only reported it.

- `E-038` (log entry) — a deviation whose cause is not isolated is registered, not ruled on
  > **Newly registered deviation**: measured **720×508**, requested 720×480. Cause not isolated (a 38 top bar + 31 header + footer may form a lower bound, or the AX resize may be clamped). Did not rule on it.


## DEV-ESC-002 — conflict

**Dimension** ESC escalation　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 4

**Rule**　When an instruction conflicts with an already-executed fact, do not execute it literally: report "mismatch + what was excluded + evidence" directly, and let the Owner or Guidance Side confirm which one governs.

**Evidence**

- `E-039` (log entry) — the instruction conflicted with the executed state; the literal requirement was not executed
  > **⚠️ One instruction conflict, not executed**: the instruction required that "§1.2/§1.1 and the §2 drag-and-drop items keep being labelled 'to be confirmed / scope TBD'",

- `E-040` (log entry) — the Guidance Side finds the conflict comes from its own stale instruction; the executor's handling was correct
  > **Correction of nature (the Guidance Side's own words)**: "This is not a question of which reading you pick — **it was I who said the stale thing**." (「这不是让你选读法的问题，是我说了过期的话。」)

- `E-041` (log entry) — "report the mismatch directly" is better than "execute literally first"
  >   The executor's "report the mismatch directly" was ratified as better than "do it literally first and come back to ask" — the latter turns one verification into two round trips, and the first output is wrong.

- `E-042` (log entry) — when hashes do not match, do not guess the normalization; report the mismatch and what was excluded
  > **Remember this one**: when a hash given by the design side does not match the measurement, **do not guess the normalization** (I tried trailing newline / CRLF / SHA-1 / MD5,


## DEV-TOL-001 — other:destructive_action_gate

**Dimension** TOL numeric bounds　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 3

**Rule**　Default gate for destructive actions: only low risk is selected by default, medium and high risk require an explicit user tick; dry-run cannot be bypassed; irreversible actions require typed text, a numeric snapshot and state cleared on cancel, all three at once.

**Evidence**

- `E-043` (log entry) — the default selection is limited to low risk
  > - Only low risk is selected by default. Medium risk (re-downloadable) and high risk (possibly non-reproducible) MUST be ticked by the user.

- `E-044` (log entry) — dry-run cannot be bypassed
  > - **dry-run cannot be bypassed**: `apply` without `--yes` only prints the plan and exits rc=2. Do not build it as

- `E-045` (log entry) — the three confirmation conditions for irreversible actions
  > - Confirmation of an irreversible action MUST be "typed text + numeric snapshot + state cleared on cancel"; all three are required.


## DEV-TOL-002 — iteration_limit

**Dimension** TOL numeric bounds　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 3

**Rule**　External calls get fixed timeout caps: signing a single object 60 seconds (on timeout SIGTERM, one retry after a 2 second grace), XPC 5 seconds, `du` 30 seconds.

**Evidence**

- `E-046` (log entry) — signing a single object gets a 60 s timeout with SIGTERM
  > 2. Signing got a watchdog `run_with_timeout`: 60 s for a single object, on timeout **SIGTERM** (2 s grace then one retry),

- `E-047` (log entry) — XPC calls get a 5 second timeout
  > 4. **XPC without a timeout hangs forever.** When the daemon is registered with launchd but fails to start, it calls back neither error nor invalidation. The UI shows "the spinner spins forever, the button stays grey". You must add your own timeout (5 seconds).

- `E-048` (log entry) — `du` gets a 30 s timeout
  > 2. `duSem` is only 4 and each `du` is single-threaded; after the 30 s timeout it still falls back to Go and runs again (the same I/O done twice).


## DEV-QUA-001 — delivery_quality

**Dimension** QUA quality floor　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 3

**Rule**　Checks and assertions must be shown falsifiable by controlled mutation; a check that never fails does not count as a check.

**Evidence**

- `E-049` (log entry) — a check must be able to fail, hence a deliberately wrong case is needed
  > - If a check never fails it is no check at all — so the signing counter-check needs a "deliberately wrong" case.

- `E-050` (log entry) — controlled mutation proves an assertion can fail
  > 113 and 35 all green; four guards rc=0. Three controlled mutations (relax the bundle id / accept the whole shared container / record a nonexistent size as 0) went red on 1, 2 and 1 items respectively.

- `E-051` (log entry) — assertion falsifiability verified by controlled mutation
  > byte-for-byte identical. Assertion falsifiability verified by two controlled mutations.


## DEV-QUA-002 — other:measurement_discipline

**Dimension** QUA quality floor　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 4

**Rule**　Numbers and conclusions must come from measurement or a script count: when a script did not run, a frame was not captured, or an array length was not counted, say so; do not claim a pass and do not count from memory.

**Evidence**

- `E-052` (log entry) — a script that did not run is truthfully recorded as not run
  > - `verify-filelist.sh` cannot run on this machine: the Go toolchain is not on PATH (`/usr/local/go` does not exist), and the script exits rc=2, refusing to skip silently. Recorded truthfully as not run; no claim of a pass.

- `E-053` (log entry) — items without evidence are written as not captured
  > … and the post-placement screenshot. Written in the report as "not captured", not as "verified".

- `E-054` (log entry) — statistics must be counted from the body by a script
  > - **A statistics table you write yourself MUST be counted from the body table by a script**, not from impression. The first version said "63 items / 47 sub-capabilities / 21 parts"; the real numbers are 61/45/18 — the percentages and totals computed from memory were all wrong.

- `E-055` (log entry) — array length must be measured, not guessed
  > - **Upstream array lengths must be counted, not guessed**: the purge output is 33 categories, not 34; the project flags are 19, not 18.
