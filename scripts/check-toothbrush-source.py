#!/usr/bin/env python3
import argparse
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS_PLANS = ROOT / "docs" / "plans"
CANONICAL_PLAN = DOCS_PLANS / "2026-06-08-toothbrush-ios-baseline.md"
NAVIGATION_LOGO_LIFECYCLE_PLAN = DOCS_PLANS / "2026-06-09-navigation-logo-lifecycle.md"
TIMER_RUN_LOOP_PLAN = DOCS_PLANS / "2026-06-09-timer-run-loop-modes.md"
NAVIGATION_LOGO_LAYOUT_PLAN = DOCS_PLANS / "2026-06-09-navigation-logo-layout.md"
CI_PLAN = DOCS_PLANS / "2026-06-10-ci-baseline.md"
MODERNIZATION_PLAN = DOCS_PLANS / "2026-06-10-swift-5-xcode-build.md"
DEADLINE_TIMER_PLAN = DOCS_PLANS / "2026-06-10-deadline-countdown.md"
HOSTED_XCTEST_PLAN = DOCS_PLANS / "2026-06-12-hosted-xctest.md"
WEAK_TIMER_PLAN = DOCS_PLANS / "2026-06-12-weak-timer-ownership.md"
MONOTONIC_DEADLINE_PLAN = DOCS_PLANS / "2026-06-13-monotonic-countdown-deadline.md"
FOREGROUND_RECONCILIATION_PLAN = DOCS_PLANS / "2026-06-13-foreground-countdown-reconciliation.md"
ROOT_OVERRIDE_PLAN = DOCS_PLANS / "2026-06-14-make-root-override-protection.md"
COUNTDOWN_COMPLETION_PLAN = DOCS_PLANS / "2026-06-14-testable-countdown-completion.md"
COUNTDOWN_LABEL_PLAN = DOCS_PLANS / "2026-06-14-countdown-label-grammar.md"
MAKE_AUTHORITY_PLAN = DOCS_PLANS / "2026-06-21-make-authority-isolation.md"
ROADMAP_RECONCILIATION_PLAN = DOCS_PLANS / "2026-06-26-toothbrush-roadmap-reconciliation.md"
CI_WORKFLOW = ROOT / ".github/workflows/check.yml"
SHARED_SCHEME = ROOT / "toothbrush.xcodeproj/xcshareddata/xcschemes/toothbrush.xcscheme"
CHECKOUT_ACTION = "actions/checkout@df4cb1c069e1874edd31b4311f1884172cec0e10"
SETUP_PYTHON_ACTION = "actions/setup-python@a309ff8b426b58ec0e2a45f0f869d46889d02405"
ALLOWED_ACTIONS = {"actions/checkout", "actions/setup-python"}
EXPECTED_WORKFLOW = """name: Check

on:
  push:
    branches:
      - master
  pull_request:
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: check-${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true

jobs:
  static-baseline:
    runs-on: ubuntu-24.04
    timeout-minutes: 5
    steps:
      - name: Check out repository
        uses: actions/checkout@df4cb1c069e1874edd31b4311f1884172cec0e10 # v6.0.3
        with:
          persist-credentials: false
      - name: Set up Python
        uses: actions/setup-python@a309ff8b426b58ec0e2a45f0f869d46889d02405 # v6.2.0
        with:
          python-version: "3.12"
      - name: Run static baseline
        run: /usr/bin/make check

  xcode-build:
    runs-on: macos-15
    timeout-minutes: 15
    env:
      DEVELOPER_DIR: /Applications/Xcode_16.4.app/Contents/Developer
    steps:
      - name: Check out repository
        uses: actions/checkout@df4cb1c069e1874edd31b4311f1884172cec0e10 # v6.0.3
        with:
          persist-credentials: false
      - name: Run XCTest
        run: /usr/bin/make test
"""


def read_text(relative_path):
    return (ROOT / relative_path).read_text(encoding="utf-8")


def require_paths():
    errors = []
    for relative_path in (
        "toothbrush.xcodeproj/project.pbxproj",
        "toothbrush/ViewController.swift",
        "toothbrush/Hex.swift",
        "toothbrush/Info.plist",
        "toothbrush/PrivacyInfo.xcprivacy",
        "toothbrushTests/toothbrushTests.swift",
        "toothbrush/Images.xcassets/AppIcon.appiconset/Icon-83.5@2x.png",
        "toothbrush/Images.xcassets/AppIcon.appiconset/Icon-AppStore-1024.png",
    ):
        if not (ROOT / relative_path).exists():
            errors.append(f"missing required file: {relative_path}")
    return errors


def docs_plan_checks():
    errors = []
    normalized_readme = " ".join(read_text("README.md").split())
    for contract in (
        "Timer XCTest Coverage",
        "17-test shared XCTest suite",
        "countdown completion without waiting for a live timer",
        "`0 seconds`, `1 second`, and `120 seconds`",
        "visible label and accessibility value",
        "exactly-once completion reset",
        "cancelled and restarted timer generations",
        "Xcode 16.4 on the pinned iPhone 16 Pro / iOS 18.5 simulator",
    ):
        if contract not in normalized_readme:
            errors.append(f"README timer coverage must preserve: {contract}")
    normalized_vision = " ".join(read_text("VISION.md").split())
    normalized_changes = " ".join(read_text("CHANGES.md").split())
    if "Keep timer completion, label grammar, accessibility, and generation-test guidance synchronized with hosted XCTest" not in normalized_vision:
        errors.append("VISION must preserve the completed timer-test documentation boundary")
    if "Reconciled three completed timer roadmap items" not in normalized_changes:
        errors.append("CHANGES must record the timer roadmap reconciliation")
    if not ROADMAP_RECONCILIATION_PLAN.exists():
        errors.append("timer roadmap reconciliation plan is missing")
    else:
        plan = ROADMAP_RECONCILIATION_PLAN.read_text(encoding="utf-8")
        if "## Status: Completed" not in plan or "Reconcile Toothbrush iOS timer roadmap items" not in plan:
            errors.append("timer roadmap reconciliation plan must record completed evidence")
    if not CANONICAL_PLAN.exists():
        errors.append("docs/plans/2026-06-08-toothbrush-ios-baseline.md is missing")
    if not NAVIGATION_LOGO_LIFECYCLE_PLAN.exists():
        errors.append("docs/plans/2026-06-09-navigation-logo-lifecycle.md is missing")
    if not TIMER_RUN_LOOP_PLAN.exists():
        errors.append("docs/plans/2026-06-09-timer-run-loop-modes.md is missing")
    if not NAVIGATION_LOGO_LAYOUT_PLAN.exists():
        errors.append("docs/plans/2026-06-09-navigation-logo-layout.md is missing")
    if not CI_PLAN.exists():
        errors.append("docs/plans/2026-06-10-ci-baseline.md is missing")
    if not MODERNIZATION_PLAN.exists():
        errors.append("docs/plans/2026-06-10-swift-5-xcode-build.md is missing")
    if not DEADLINE_TIMER_PLAN.exists():
        errors.append("docs/plans/2026-06-10-deadline-countdown.md is missing")
    if not HOSTED_XCTEST_PLAN.exists():
        errors.append("docs/plans/2026-06-12-hosted-xctest.md is missing")
    if not WEAK_TIMER_PLAN.exists():
        errors.append("docs/plans/2026-06-12-weak-timer-ownership.md is missing")
    if not MONOTONIC_DEADLINE_PLAN.exists():
        errors.append("docs/plans/2026-06-13-monotonic-countdown-deadline.md is missing")
    if not FOREGROUND_RECONCILIATION_PLAN.exists():
        errors.append("docs/plans/2026-06-13-foreground-countdown-reconciliation.md is missing")
    if not ROOT_OVERRIDE_PLAN.exists():
        errors.append("docs/plans/2026-06-14-make-root-override-protection.md is missing")
    if not COUNTDOWN_COMPLETION_PLAN.exists():
        errors.append("docs/plans/2026-06-14-testable-countdown-completion.md is missing")
    if not COUNTDOWN_LABEL_PLAN.exists():
        errors.append("docs/plans/2026-06-14-countdown-label-grammar.md is missing")
    if not MAKE_AUTHORITY_PLAN.exists():
        errors.append("docs/plans/2026-06-21-make-authority-isolation.md is missing")
    if not CI_WORKFLOW.exists():
        errors.append(".github/workflows/check.yml is missing")
    if not SHARED_SCHEME.exists():
        errors.append("toothbrush.xcodeproj must include the shared toothbrush test scheme")

    plans = sorted(DOCS_PLANS.glob("*.md")) if DOCS_PLANS.exists() else []
    if not plans:
        errors.append("docs/plans must contain at least one completed plan")

    for plan_path in plans:
        plan = plan_path.read_text(encoding="utf-8")
        if "Status: Completed" not in plan or "make check" not in plan:
            errors.append(f"{plan_path.relative_to(ROOT)} must record completed status and make check verification")

    for relative_path in ("README.md", "SECURITY.md", "VISION.md", "CHANGES.md"):
        if "foreground countdown reconciliation" not in read_text(relative_path).lower():
            errors.append(f"{relative_path} must document foreground countdown reconciliation")
        if "testable countdown completion" not in read_text(relative_path).lower():
            errors.append(f"{relative_path} must document testable countdown completion")
        if "countdown label grammar" not in read_text(relative_path).lower():
            errors.append(f"{relative_path} must document countdown label grammar")

    if COUNTDOWN_COMPLETION_PLAN.exists():
        completion_plan = COUNTDOWN_COMPLETION_PLAN.read_text(encoding="utf-8")
        for fragment in (
            "focused countdown-state XCTest coverage passed",
            "repository and external-directory `make check` passed",
            "hostile countdown-state mutations were rejected",
        ):
            if fragment not in completion_plan:
                errors.append(f"countdown completion plan is missing verification evidence: {fragment}")

    return errors


def project_checks():
    errors = docs_plan_checks() + require_paths()
    if errors:
        return errors

    workflow = CI_WORKFLOW.read_text(encoding="utf-8")
    if workflow != EXPECTED_WORKFLOW:
        errors.append("GitHub Actions workflow must match the reviewed Toothbrush validation contract")
    for fragment in (
        "permissions:",
        "contents: read",
        "workflow_dispatch:",
        "concurrency:",
        "cancel-in-progress: true",
        "runs-on: ubuntu-24.04",
        "runs-on: macos-15",
        "timeout-minutes: 5",
        "timeout-minutes: 15",
        "DEVELOPER_DIR: /Applications/Xcode_16.4.app/Contents/Developer",
        f"{CHECKOUT_ACTION} # v6.0.3",
        f"{SETUP_PYTHON_ACTION} # v6.2.0",
        "persist-credentials: false",
        'python-version: "3.12"',
        "run: /usr/bin/make check",
        "- name: Run XCTest",
        "run: /usr/bin/make test",
    ):
        if fragment not in workflow:
            errors.append(f"GitHub Actions workflow is missing expected setting: {fragment}")
    if workflow.count(f"uses: {CHECKOUT_ACTION}") != 2:
        errors.append("GitHub Actions workflow must use the approved checkout action twice")
    if workflow.count(f"uses: {SETUP_PYTHON_ACTION}") != 1:
        errors.append("GitHub Actions workflow must use the approved Python setup action once")
    if workflow.count("persist-credentials: false") != 2:
        errors.append("GitHub Actions checkout steps must not persist credentials")
    if not re.search(r"(?m)^permissions:\n  contents: read\n\nconcurrency:", workflow):
        errors.append("GitHub Actions workflow must keep exact read-only top-level permissions")
    if "pull_request_target:" in workflow:
        errors.append("GitHub Actions workflow must not use pull_request_target")
    for action, revision in re.findall(
        r"^\s*(?:-\s*)?uses:\s*([^@\s]+)@([^\s#]+)", workflow, flags=re.MULTILINE
    ):
        if action not in ALLOWED_ACTIONS:
            errors.append(f"GitHub Actions action {action} is not approved")
        if not re.fullmatch(r"[a-f0-9]{40}", revision):
            errors.append(f"GitHub Actions action {action} must be pinned to a full commit SHA")

    for docs_path in ("README.md", "VISION.md", "SECURITY.md", "CHANGES.md"):
        if "GitHub Actions" not in read_text(docs_path):
            errors.append(f"{docs_path} must mention the GitHub Actions baseline")
    documentation_contracts = {
        "README.md": "continuous monotonic deadline",
        "SECURITY.md": "does not depend on wall-clock changes",
        "VISION.md": "independent of device wall-clock changes",
        "CHANGES.md": "required-reason privacy manifest coverage",
    }
    for docs_path, fragment in documentation_contracts.items():
        if fragment not in read_text(docs_path):
            errors.append(f"{docs_path} must document the monotonic countdown boundary")

    project = read_text("toothbrush.xcodeproj/project.pbxproj")
    for fragment in (
        "toothbrushTests",
        "IPHONEOS_DEPLOYMENT_TARGET = 12.0;",
        "SWIFT_VERSION = 5.0;",
        "PRODUCT_BUNDLE_IDENTIFIER = com.garethpaul.toothbrush;",
        "PRODUCT_BUNDLE_IDENTIFIER = com.garethpaul.toothbrushTests;",
        "PrivacyInfo.xcprivacy in Resources",
    ):
        if fragment not in project:
            errors.append(f"project is missing expected setting: {fragment}")
    if "IPHONEOS_DEPLOYMENT_TARGET = 8.3;" in project:
        errors.append("project must not retain the unsupported iOS 8.3 deployment target")

    makefile = read_text("Makefile")
    root_assignments = re.findall(r"^(?:override\s+)?ROOT\s*[:+?]?=", makefile, re.MULTILINE)
    if len(root_assignments) != 1:
        errors.append("Makefile must contain exactly one protected repository-root declaration")
    for fragment in (
        ".DEFAULT_GOAL := check",
        ".PHONY: __repository-make-authority build check contract-test lint root-test test verify",
        "override PYTHON := $(value PYTHON)",
        "override XCODEBUILD := $(value XCODEBUILD)",
        "PYTHON must be a literal executable path, not Make syntax",
        "XCODEBUILD must be a literal executable path, not Make syntax",
        "override SHELL := /bin/sh",
        "build check contract-test lint root-test test verify __repository-make-authority: override SHELL := /bin/sh",
        "build check contract-test lint root-test test verify __repository-make-authority: override .SHELLFLAGS := -c",
        "MAKEFLAGS must not be overridden for repository verification",
        "non-executing or error-ignoring MAKEFLAGS are not supported",
        "MAKEFILES must be empty",
        "MAKEFILE_LIST must not be overridden",
        "override REPOSITORY_SHELL_LITERAL",
        "override REPOSITORY_ROOT_LITERAL :=",
        "override REPOSITORY_PYTHON_LITERAL :=",
        "override REPOSITORY_XCODEBUILD_LITERAL :=",
        "build check contract-test lint root-test test verify:: __repository-make-authority",
        "define REPOSITORY_PUBLIC_RECIPES",
        "build:: lint",
        "contract-test::",
        "'$(REPOSITORY_PYTHON_LITERAL)' '$(REPOSITORY_ROOT_LITERAL)/scripts/test_workflow_contract.py'",
        "root-test::",
        "/bin/sh '$(REPOSITORY_ROOT_LITERAL)/scripts/test-makefile-root.sh'",
        "verify:: root-test lint contract-test test build",
        "check:: verify",
        "$(eval $(REPOSITORY_PUBLIC_RECIPES))",
        "'$(REPOSITORY_ROOT_LITERAL)/scripts/check-toothbrush-source.py'",
        "'$(REPOSITORY_ROOT_LITERAL)/toothbrush.xcodeproj'",
        "-scheme toothbrush",
        "-destination 'platform=iOS Simulator,name=iPhone 16 Pro,OS=18.5'",
        "CODE_SIGNING_ALLOWED=NO test",
        "-target toothbrushTests",
        "-sdk iphonesimulator",
        "CODE_SIGNING_ALLOWED=NO",
        "ONLY_ACTIVE_ARCH=NO",
        "DISABLE_MANUAL_TARGET_ORDER_BUILD_WARNING=YES",
    ):
        if fragment not in makefile:
            errors.append(f"Makefile is missing expected build setting: {fragment}")

    if "docs/plans/2026-06-14-make-root-override-protection.md" not in read_text("README.md"):
        errors.append("README must index Make root override protection evidence")
    if "docs/plans/2026-06-21-make-authority-isolation.md" not in read_text("README.md"):
        errors.append("README must index Make authority isolation evidence")
    for docs_path in ("README.md", "CHANGES.md", "docs/plans/2026-06-21-make-authority-isolation.md"):
        text = re.sub(r"\s+", " ", read_text(docs_path)).lower()
        if "startup files are parsed before repository checks can reject them" not in text:
            errors.append(f"{docs_path} must document the startup-file fail-after-parse boundary")
        if "later recipe replacement" not in text:
            errors.append(f"{docs_path} must document later recipe replacement protection")
        if "target-specific" not in text:
            errors.append(f"{docs_path} must document target-specific Make variable protection")
        if "non-override shell" not in text:
            errors.append(f"{docs_path} must document non-override shell variable protection")
        if "override" not in text or "outside" not in text:
            errors.append(f"{docs_path} must document caller override directives as outside the local boundary")

    scheme = SHARED_SCHEME.read_text(encoding="utf-8")
    for fragment in (
        'BlueprintIdentifier = "7F2D998C1B10E62F00668E52"',
        '<TestableReference',
        'skipped = "NO"',
    ):
        if fragment not in scheme:
            errors.append(f"shared XCTest scheme is missing: {fragment}")
    if scheme.count('BlueprintIdentifier = "7F2D99A11B10E62F00668E52"') != 2:
        errors.append("shared XCTest scheme must reference the test target in build and test actions")
    if scheme.count('BuildableName = "toothbrushTests.xctest"') != 2:
        errors.append("shared XCTest scheme must build and execute the test bundle")

    app_delegate = read_text("toothbrush/AppDelegate.swift")
    if "@main" not in app_delegate or "UIApplication.LaunchOptionsKey" not in app_delegate:
        errors.append("AppDelegate must use the modern Swift application entry point")

    view_controller = read_text("toothbrush/ViewController.swift")
    legacy_fragments = (
        "@UIApplicationMain",
        "NSTimer",
        "NSRunLoop",
        "CGRectMake",
        "imageWithRenderingMode",
        "animateWithDuration",
        ".hidden =",
        "second--",
    )
    combined_source = app_delegate + view_controller
    for fragment in legacy_fragments:
        if fragment in combined_source:
            errors.append(f"Swift 2-era API must not return: {fragment}")

    app_plist = read_text("toothbrush/Info.plist")
    if "<string>armv7</string>" in app_plist:
        errors.append("app plist must not require the obsolete armv7 capability")
    if "$(PRODUCT_BUNDLE_IDENTIFIER)" not in app_plist:
        errors.append("app plist must use the target product bundle identifier")
    privacy_manifest = read_text("toothbrush/PrivacyInfo.xcprivacy")
    for fragment in (
        "NSPrivacyAccessedAPICategorySystemBootTime",
        "35F9.1",
        "<key>NSPrivacyTracking</key>",
        "<false/>",
        "<key>NSPrivacyCollectedDataTypes</key>",
    ):
        if fragment not in privacy_manifest:
            errors.append(f"privacy manifest is missing timer disclosure: {fragment}")

    app_icons = read_text("toothbrush/Images.xcassets/AppIcon.appiconset/Contents.json")
    for filename in ("Icon-83.5@2x.png", "Icon-AppStore-1024.png"):
        if f'"filename" : "{filename}"' not in app_icons:
            errors.append(f"app icon catalog is missing modern size: {filename}")

    tests = read_text("toothbrushTests/toothbrushTests.swift")
    for fragment in (
        "import UIKit",
        "@testable import toothbrush",
        "testHexColorParsesTrimmedHashValue",
        "testHexColorRejectsPartialInput",
        "testHexColorRejectsShorthandAndOverlongValues",
        'toColor("#FFF"), UIColor.gray',
        'toColor("#EA0796EA"), UIColor.gray',
        "testRemainingSecondsUsesMonotonicDeadlineInsteadOfTickCount",
        "let start: TimeInterval = 1_000",
        "let deadline = start + 120",
        "now: start + 1.1",
        "now: start + 120.1",
        "testCountdownStateMakesCompletionImmediatelyTestable",
        ".running(seconds: 120)",
        "countdownState(until: deadline, now: deadline - 0.1),\n            .running(seconds: 1)",
        "countdownState(until: deadline, now: deadline),\n            .completed",
        "countdownState(until: deadline, now: deadline + 1),\n            .completed",
        "testCountdownLabelUsesSingularAndPluralGrammar",
        "testCountdownLabelKeepsVisibleAndAccessibilityTextInSync",
        'countdownLabelText(for: 0), "0 seconds"',
        'countdownLabelText(for: 1), "1 second"',
        'countdownLabelText(for: 120), "120 seconds"',
        "testRemainingSecondsClampsIntervalsLargerThanIntMax",
        "testRemainingSecondsClampsElapsedDeadlinesToZero",
        "remainingWholeSeconds(until: 1_000, now: 1_120.6), 0",
        "testRemainingSecondsTreatsInvalidClockValuesAsCompleted",
        "testCompletedCountdownResetsOnlyOnce",
        "testCancelledCountdownIgnoresItsStaleTimerGeneration",
        "testRestartedCountdownIgnoresPreviousTimerGeneration",
        "testRestartInvalidatesPreviousTimer",
        "testStartAndStopKeepPromptVisibilityDeterministic",
        "testActivationReconciliationCompletesOnlyOnce",
        "testRepeatingTimerDoesNotRetainDepartedController",
    ):
        if fragment not in tests:
            errors.append(f"XCTest coverage is missing: {fragment}")
    if "func testExample()" in tests or "func testPerformanceExample()" in tests:
        errors.append("placeholder XCTest methods must not replace behavior coverage")
    return errors


def timer_checks():
    errors = require_paths()
    if errors:
        return errors

    source = read_text("toothbrush/ViewController.swift")
    setup = re.search(r"func setupTimer\(\).*?@objc func subtractTime", source, re.S)
    setup_body = setup.group(0) if setup else ""
    subtract = re.search(r"@objc func subtractTime\(\).*?override func viewWillDisappear", source, re.S)
    subtract_body = subtract.group(0) if subtract else ""
    appear = re.search(r"override func viewWillAppear\(_ animated: Bool\).*?override func viewDidLayoutSubviews", source, re.S)
    appear_body = appear.group(0) if appear else ""
    layout = re.search(r"override func viewDidLayoutSubviews\(\).*?func setupTimer", source, re.S)
    layout_body = layout.group(0) if layout else ""
    disappear = re.search(r"override func viewWillDisappear\(_ animated: Bool\).*?func showNavigationLogo", source, re.S)
    disappear_body = disappear.group(0) if disappear else ""
    reset = re.search(r"func stopTimerAndResetPrompt\(\)\s*\{(?P<body>.*?)\n\s*\}", source, re.S)
    reset_body = reset.group("body") if reset else ""
    deinit = re.search(r"deinit\s*\{(?P<body>.*?)\n\s*\}", source, re.S)
    deinit_body = deinit.group("body") if deinit else ""
    if "timer?.invalidate()" not in setup_body:
        errors.append("setupTimer must invalidate any existing timer before scheduling")
    if "timerEndTime = continuousTime() + TimeInterval(second)" not in setup_body:
        errors.append("setupTimer must establish a monotonic countdown deadline")
    if "timer?.tolerance = 0.1" not in setup_body:
        errors.append("setupTimer must set a small tolerance on the repeating timer")
    if "RunLoop.main.add(timer, forMode: .common)" not in setup_body:
        errors.append("setupTimer must add the countdown timer to common run-loop modes")
    if "Timer.scheduledTimer(withTimeInterval: 1.0, repeats: true)" not in setup_body:
        errors.append("setupTimer must use the block-based repeating timer API")
    if "{ [weak self] _ in" not in setup_body:
        errors.append("setupTimer must not retain the controller through its timer callback")
    if "self?.timerDidFire(generation: generation)" not in setup_body:
        errors.append("the weak timer callback must forward its captured generation")
    for fragment in (
        "timerGeneration &+= 1",
        "let generation = timerGeneration",
    ):
        if fragment not in setup_body:
            errors.append(f"setupTimer generation ownership is missing: {fragment}")
    if "target: self" in setup_body or "selector: #selector(subtractTime)" in setup_body:
        errors.append("setupTimer must not use the retaining target-selector timer API")
    for fragment in (
        "enum CountdownState: Equatable",
        "case running(seconds: Int)",
        "case completed",
        "func countdownState(",
        "let remainingSeconds = remainingWholeSeconds(until: endTime, now: now)",
        "remainingSeconds > 0 ? .running(seconds: remainingSeconds) : .completed",
    ):
        if fragment not in source:
            errors.append(f"testable countdown state is missing: {fragment}")
    if "switch countdownState(until: timerEndTime, now: now)" not in subtract_body:
        errors.append("countdown ticks must use the testable countdown state")
    for fragment in (
        "func timerDidFire(",
        "generation: UInt",
        "guard generation == timerGeneration else",
        "reconcileCountdown(now: now)",
    ):
        if fragment not in subtract_body:
            errors.append(f"stale timer callback protection is missing: {fragment}")
    inactive_guard = (
        "guard let timerEndTime = timerEndTime else {\n"
        "            return\n"
        "        }"
    )
    if inactive_guard not in subtract_body:
        errors.append("inactive countdown reconciliation must not repeat terminal reset side effects")
    for fragment in (
        "func countdownLabelText(for seconds: Int) -> String",
        'seconds == 1 ? "second" : "seconds"',
        'return "\\(seconds) \\(unit)"',
        "let labelText = countdownLabelText(for: second)",
    ):
        if fragment not in source:
            errors.append(f"countdown label grammar is missing: {fragment}")
    for fragment in (
        "case .running(let remainingSeconds):",
        "second = remainingSeconds",
        "case .completed:",
    ):
        if fragment not in subtract_body:
            errors.append(f"countdown state integration is missing: {fragment}")
    if "stopTimerAndResetPrompt()" not in subtract_body:
        errors.append("countdown completion must stop the timer through the shared reset path")
    if "second -= 1" in subtract_body:
        errors.append("countdown ticks must not assume every timer callback is exactly one second apart")
    if "stopTimerAndResetPrompt()" not in disappear_body:
        errors.append("view disappearance must stop the timer through the shared reset path")
    activation_observer = (
        "NotificationCenter.default.addObserver(\n"
        "            self,\n"
        "            selector: #selector(applicationDidBecomeActive(_:)),\n"
        "            name: UIApplication.didBecomeActiveNotification,\n"
        "            object: nil\n"
        "        )"
    )
    if activation_observer not in source:
        errors.append("countdown must observe application activation through its reconciliation handler")
    activation_removal = (
        "NotificationCenter.default.removeObserver(\n"
        "            self,\n"
        "            name: UIApplication.didBecomeActiveNotification,\n"
        "            object: nil\n"
        "        )"
    )
    if activation_removal not in deinit_body:
        errors.append("controller teardown must remove the matching application activation observer")
    active_handler = (
        "@objc func applicationDidBecomeActive(_ notification: Notification) {\n"
        "        guard timerEndTime != nil else {\n"
        "            return\n"
        "        }\n"
        "        subtractTime()\n"
        "    }"
    )
    if active_handler not in source:
        errors.append("countdown application activation handler is missing")
    if "func applicationDidBecomeActive" in source and "remainingWholeSeconds" in source[source.find("func applicationDidBecomeActive"):source.find("override func viewWillDisappear")]:
        errors.append("application activation must not duplicate countdown arithmetic")
    if "showNavigationLogo()" not in appear_body:
        errors.append("view appearance must reattach the navigation logo")
    if "super.viewDidLayoutSubviews()" not in layout_body:
        errors.append("layout updates must call super.viewDidLayoutSubviews()")
    if "updateNavigationLogoFrame()" not in layout_body:
        errors.append("layout updates must recenter the navigation logo")
    if "removeNavigationLogo()" not in disappear_body:
        errors.append("view disappearance must remove the navigation logo")
    for fragment in (
        "timer?.invalidate()",
        "timer = nil",
        "timerGeneration &+= 1",
        "timerEndTime = nil",
        "second = 0",
        "updateTimerLabel()",
        "brushText.layer.removeAllAnimations()",
        "brushText.alpha = 0",
        "brushBtn.isHidden = false",
        "brushText.isHidden = true",
    ):
        if fragment not in reset_body:
            errors.append(f"shared timer reset path is missing: {fragment}")
    if "timer?.invalidate()" not in deinit_body:
        errors.append("ViewController must invalidate its timer during deinit")
    if "removeNavigationLogo()" not in deinit_body:
        errors.append("ViewController must remove the navigation logo during deinit")
    for fragment in (
        "func showNavigationLogo()",
        "if let logoView = logoView",
        "func updateNavigationLogoFrame()",
        "logoView.frame.origin.x = (view.bounds.width - logoView.frame.width) / 2",
        "logoView.frame.origin.y = 20",
        "logoView.superview == nil",
        "addSubview(logoView)",
        "bringSubviewToFront(logoView)",
        "func removeNavigationLogo()",
        "logoView?.removeFromSuperview()",
    ):
        if fragment not in source:
            errors.append(f"navigation logo lifecycle is missing: {fragment}")
    if source.count("updateNavigationLogoFrame()") < 4:
        errors.append("navigation logo frame must be refreshed during setup, layout, and reattachment")
    for fragment in (
        "until endTime: TimeInterval",
        "now: TimeInterval = continuousTime()",
        "guard endTime.isFinite, now.isFinite else",
        "guard remaining > 0 else",
        "guard remaining < Double(Int.max) else",
        "return Int.max",
        "return Int(ceil(remaining))",
    ):
        if fragment not in source:
            errors.append(f"deadline countdown helper is missing: {fragment}")
    for fragment in (
        "import Darwin",
        "mach_continuous_time()",
        "mach_timebase_info(&info)",
        "nanoseconds / 1_000_000_000",
    ):
        if fragment not in source:
            errors.append(f"continuous sleep-aware clock is missing: {fragment}")
    if "ProcessInfo.processInfo.systemUptime" in source:
        errors.append("countdown must not use awake-only systemUptime")
    if "timerEndDate" in source or "Date().addingTimeInterval" in source:
        errors.append("countdown deadlines must not depend on the wall clock")

    return errors


def color_checks():
    errors = require_paths()
    if errors:
        return errors

    source = read_text("toothbrush/Hex.swift")
    for fragment in (
        "hex.trimmingCharacters(in: .whitespacesAndNewlines).uppercased()",
        "cString.removeFirst()",
        "let scanner = Scanner(string: cString)",
        "scanner.scanHexInt64(&rgbValue)",
        "!scanner.isAtEnd",
    ):
        if fragment not in source:
            errors.append(f"modern hex parser is missing: {fragment}")

    return errors


def accessibility_checks():
    errors = require_paths()
    if errors:
        return errors

    source = read_text("toothbrush/ViewController.swift")
    for fragment in (
        "setupAccessibility()",
        'seconds.accessibilityLabel = "Brushing timer"',
        "seconds.accessibilityValue = seconds.text",
        'brushBtn.accessibilityLabel = "Start brushing timer"',
        'brushBtn.accessibilityHint = "Starts a two minute brushing countdown"',
        'brushText.accessibilityLabel = "Brushing reminder"',
        "func updateTimerLabel()",
        "seconds.accessibilityValue = labelText",
    ):
        if fragment not in source:
            errors.append(f"accessibility setup is missing: {fragment}")
    if source.count("updateTimerLabel()") < 3:
        errors.append("timer updates must keep visible text and accessibility value in sync")

    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("project", "timer", "color", "accessibility"), required=True)
    args = parser.parse_args()

    checks = {
        "project": project_checks,
        "timer": timer_checks,
        "color": color_checks,
        "accessibility": accessibility_checks,
    }
    errors = checks[args.mode]()
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(f"{args.mode} checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
