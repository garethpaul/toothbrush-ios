# Changes

## 2026-07-16 22:30 - Tests - Made two guards provable by execution

### Summary

Added discriminating XCTest coverage for the `remainingWholeSeconds` zero clamp
and the six-digit hex length guard. Both guards ship correct; neither was
provable by the executed suite, and the hex length guard was bound by no layer
at all. This closes a verification gap rather than fixing a live defect.

### Work completed

- Asserted the zero clamp with a clearly elapsed deadline. The previous
  `now: start + 120.1` case leaves `-0.1` remaining, and `Int(ceil(-0.1))` is
  `0`, so it passed with or without the clamp.
- Asserted the hex length guard with shorthand `#FFF` and overlong `#EA0796EA`
  values, which parse as valid hex but are not six digits.
- Registered both test names and their discriminating literals in the static
  test registry, and synchronized the documented suite size to 17 tests.
- Added no comment stripper and no new guard text fragment, because an executing
  fixture already rejects the comment, neuter, and bypass variants that
  source-text assertions cannot reach.

### Validation

- `/usr/bin/make check` passed from the checkout.
- Hosted `ubuntu-24.04` and `macos-15` jobs passed, executing 17 tests with 0
  failures.
- Measured on hosted Xcode: with the clamp commented out and the length guard
  deleted, the pre-change suite reported 15 tests, 0 failures, `TEST SUCCEEDED`
  and the static gate exited 0. The new tests reject both mutations.

## 2026-06-26 11:38 - Audit - No actionable timer defect found

### Summary

Re-audited the current timer, lifecycle, accessibility, color parsing, Xcode
project, hosted workflow, security guidance, and reconciled roadmap after the
latest default-branch merge. No new correctness or security change was
warranted.

### Work completed

- Confirmed deadline arithmetic fails closed for non-finite clock values and
  clamps intervals larger than `Int.max`.
- Confirmed stale timer generations, repeated completion, restarts, activation,
  view disappearance, weak timer ownership, prompt reset, and accessibility
  synchronization remain covered by source contracts and the shared tests.
- Confirmed full hex parsing, Make authority isolation, immutable workflow
  actions, and the completed roadmap record remain internally consistent.

### Validation

- `/usr/bin/make check` passed from the checkout and through the absolute
  Makefile path from `/tmp`.
- Both runs passed 35 Make authority cases, 17 workflow mutations, and all
  project, timer, color, and accessibility source contracts.
- Native Xcode build and XCTest execution skipped locally because `xcodebuild`
  is unavailable; hosted Xcode remains the exact-head authority.

### Bugs / findings

- None actionable. The audited implementation and maintained guidance agree.

### Blockers

- No portable blocker. Native validation requires the hosted macOS runner.

### Next action

- Continue to the next public repository after hosted exact-head validation,
  review, and merge of this audit record.

## 2026-06-26 02:16 - P2 - Reconcile completed timer roadmap work

### Summary

Reconciled three completed timer roadmap items against the maintained Swift
source, completed plans, 15-test shared XCTest suite, static contracts, and
hosted Xcode workflow.

### Work completed

- Documented pure countdown completion coverage that does not wait for a live
  two-minute timer.
- Documented singular/plural label assertions and the shared visible/accessibility
  update path.
- Documented exactly-once reset, stale generation, restart, prompt, activation,
  and weak timer ownership coverage.
- Removed only the three completed next-priority entries and replaced them with
  an ongoing documentation/test synchronization boundary.

### Threads

- None. The cycle was completed directly after excluding repositories with
  active public pull requests.

### Files changed

- `README.md` — added the maintained timer XCTest coverage guide.
- `VISION.md` — retired completed timer priorities and preserved synchronization.
- `scripts/check-toothbrush-source.py` — added fail-closed roadmap documentation contracts.
- `docs/plans/2026-06-26-toothbrush-roadmap-reconciliation.md` — recorded the plan.

### Validation

- `python3 scripts/check-toothbrush-source.py --mode project` — passed after an expected red contract run.
- Eleven hostile roadmap mutations — all rejected across coverage heading,
  test count, completion, grammar, accessibility, reset, timer generations,
  hosted authority, roadmap, history, and plan status.
- `/usr/bin/make check` — passed from the checkout and an external working
  directory with 35 Make authority cases, 17 workflow mutations, and all
  project, timer, color, and accessibility contracts. The Linux host reported
  the documented Xcode/XCTest skip.

### Bugs / findings

- VISION still described testable completion, label grammar, and expanded
  simulator assertions as future work even though all three had completed plans,
  source integration, static contracts, native tests, and hosted execution.

### Blockers

- Native XCTest cannot run on this Linux host; hosted Xcode 16.4 remains the
  exact-head authority.

### Next action

- Keep timer behavior docs synchronized when the shared XCTest suite or pinned
  simulator destination changes.

## 2026-06-21

- Isolated repository verification from caller-controlled Make roots, shells,
  non-executing modes, and tool syntax. Startup files are parsed before
  repository checks can reject them, so the documented local boundary now treats
  those files as caller-supplied Make programs.
- Blocked later recipe replacement of public Make aliases with double-colon
  target definitions.
- Embedded reviewed root and tool values into checked-in recipes before later
  target-specific Make variables can alter them.
- Pinned `/bin/sh -c` target-specifically for public aliases so later
  non-override shell variables cannot spoof guard or recipe success.
- Documented caller-supplied Make programs that use GNU Make `override`
  directives as outside the local boundary.
- Added adversarial Make and workflow regression coverage and pinned both
  hosted gates to `/usr/bin/make`.

## 2026-06-19

- Clamped invalid and unrepresentable countdown intervals so deadline
  reconciliation cannot trap while converting extreme `TimeInterval` values.
- Added per-run timer generations so callbacks from cancelled or restarted
  countdowns cannot mutate the current run.
- Made inactive countdown reconciliation a no-op, preserving exactly-once
  completion reset behavior across timer and application-activation callbacks.
- Expanded native XCTest and static contracts for restart, cancellation,
  activation, controller deallocation, extreme clocks, and terminal state.

## 2026-06-14

- Corrected countdown label grammar so the final running value reads and is
  announced as `1 second` instead of `1 seconds`.
- Added a testable countdown completion state so running and completed
  deadline transitions can be verified immediately without a live timer.

## 2026-06-13

- Added foreground countdown reconciliation so an active timer refreshes
  immediately when the application becomes active again.
- Moved the brushing deadline from wall-clock `Date` values to a continuous
  monotonic clock so device clock adjustments and sleep cannot alter a running
  countdown, with required-reason privacy manifest coverage.

## 2026-06-12

- Replaced target-selector timer ownership with a weak block callback so the
  repeating timer cannot retain its view controller.
- Added a shared Xcode scheme and changed hosted macOS validation from
  compile-only coverage to executing all offline XCTest cases on a pinned
  iPhone simulator.

## 2026-06-10

- Derived countdown values from a real-time deadline so delayed timer callbacks
  do not stretch the two-minute brushing interval, with XCTest coverage.
- Migrated the app and test target from Swift 2-era UIKit APIs to Swift 5 and
  raised the deployment target from iOS 8.3 to iOS 12.
- Replaced placeholder XCTest coverage with real valid and invalid hex-color
  parser assertions.
- Added a macOS 15/Xcode 16.4 CI job that compiles the app and XCTest target,
  while fixing the portable job to Ubuntu 24.04 with concurrency cancellation.
- Completed the modern app icon catalog with 167-pixel iPad and 1024-pixel App
  Store assets derived from the existing toothbrush artwork.
- Made Makefile verification independent of the caller's working directory and
  extended static contracts for the modern project and hosted build.
- Added a least-privilege GitHub Actions workflow that runs the SDK-free
  `make check` baseline with commit-pinned Node 24 actions and a bounded
  runtime, read-only permissions, and credential-free checkout.

## 2026-06-09

- Recentered the custom navigation logo during layout passes and extended
  static timer checks to require the layout refresh.
- Added the brushing countdown timer to common run-loop modes so UI
  interactions do not pause ticks.
- Reattached the custom navigation logo on view appearance and removed it on
  view disappearance, not only controller teardown.
- Extended static timer checks to require navigation logo appearance and
  disappearance lifecycle coverage.
- Added a small scheduling tolerance to the repeating countdown timer and
  extended static timer checks to require it.
- Reset the brushing prompt alpha when the shared timer reset path stops the
  repeating animation.
- Reset the countdown value and synchronized timer label when the shared reset
  path runs.
- Extended timer lifecycle checks to require reset-state label synchronization.
- Added a shared timer reset path and call it when the view disappears.
- Extended timer lifecycle checks to require the view-disappear reset path.

## 2026-06-08

- Removed the custom navigation logo during controller teardown and tightened
  the static deinit lifecycle check.
- Ignored Python bytecode caches produced by local checker syntax validation.
- Added timer/start/prompt accessibility labels and static checks that keep the
  timer accessibility value synchronized with visible countdown text.
- Added `make check` as the shared repository verification alias.
- Hardened the hex color helper so invalid or partially parsed color strings
  fall back to gray instead of silently becoming black.
- Extended `make test` with a source check for hex color parser validation.
- Added a Makefile verification gate for project metadata and timer lifecycle
  source checks.
- Fixed repeated Start taps so an existing countdown timer is invalidated before
  scheduling a new one.
- Clamped countdown completion at zero and stopped repeating brush-text
  animations when the timer finishes.
- Invalidated the timer when the view controller is deallocated.
- Added canonical `docs/plans` coverage and made project checks require
  completed plans.
