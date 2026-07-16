# Guard Fixture Discrimination

## Status: Completed

## Context

The repository pins guard text with static source contracts and executes a
shared XCTest suite on hosted Xcode. Two guards were bound only by text or by
fixtures that could not distinguish the guarded expression from the unguarded
one, so the strongest available layer was not actually protecting them.

The zero clamp in `remainingWholeSeconds` was exercised only at
`now: start + 120.1`. That leaves a remaining interval of `-0.1`, and
`Int(ceil(-0.1))` is `0` — exactly what the clamp returns — so the assertion
passed with or without the clamp. The six-digit hex length guard in `Hex.swift`
had no static contract fragment and no fixture that supplied a wrong-length
value, so its removal changed behavior silently.

## Priority

Make both guards provable by execution, so that commenting out, neutering, or
deleting them fails the hosted suite rather than passing it.

## Requirements

- Assert the zero clamp with a clearly elapsed deadline whose unclamped result
  is a negative value the clamped expression cannot return.
- Assert the hex length guard with shorthand and overlong values that parse as
  valid hex but are not six digits.
- Bind the new test names and their discriminating literals to the existing
  static test registry.
- Keep the documented suite size synchronized with the executed suite.
- Preserve continuous-clock timing, shared completion reset, weak timer
  ownership, accessibility synchronization, and the iOS 12 floor.

## Verification

- The full repository `make check` passed before and after the change.
- Hosted `make check` and `make test` passed on `ubuntu-24.04` and `macos-15`,
  executing 17 tests with 0 failures.
- Both guards were measured on hosted Xcode, not reasoned about: with the zero
  clamp commented out and the hex length guard deleted, the pre-change suite
  executed 15 tests with 0 failures and reported `TEST SUCCEEDED`, while the
  static gate exited 0. The same two mutations fail the new suite.
- Deleting the zero clamp is rejected by the static contract; deleting the hex
  length guard was rejected by no layer at all before this change.
- No comment stripper or additional source-text fragment was added for either
  guard, because an executing fixture rejects comment, neuter, and bypass
  variants that no source-text assertion can reach.

## Scope Boundary

This change does not alter shipped countdown or color behavior, which was and
remains correct. It closes a verification gap and does not fix a live defect. It
does not shorten the two-minute brushing interval, add shorthand hex support,
change the gray fallback contract, or restructure the static gate.
