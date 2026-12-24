---
title: Tunable Defaults
version: 1.0.0
updated: 2026-12-24
---

# Tunable Defaults

**Everything in this file is SOFT.** These are starting points, not architecture. Any value here may be changed for a project with a one-line reason. An installer update keeps the project's copy of this file.

Package choices, version floors, and SDK defaults go stale on their own. The check date is the `tech-defaults` entry in `freshness.json`. When it is overdue, check the current documentation before using a value, and update this file with what you find.

Package **versions** are deliberately absent: `pubspec.yaml` and `pubspec.lock` own them. Run `flutter pub add <package>` to get a current one.

## Flutter packages

An existing project keeps what it already uses. These are for a new project.

| Concern | Default | Notes |
|---|---|---|
| Design library | `material_ui`, `cupertino_ui` | Separate packages since Flutter 3.47. They replace `package:flutter/material.dart` and `cupertino.dart`, which are deprecated from 3.50. |
| State and dependency injection | `flutter_riverpod` | Riverpod 3 retries a failed provider by itself. Do not add a second retry inside the repository; pick one place. |
| Navigation | `go_router` | Recommended by Flutter's architecture guide. Feature-complete: expect fixes, not features. |
| Local database | `drift` | Works on all five platforms. Migrations are tested code. |
| Small settings | `shared_preferences` | Never for secrets (`app-security` H2). |
| Secrets | `flutter_secure_storage` | Needs setup on every platform; see `flutter-apps/reference.md`. |
| HTTP | `http` | Move to `dio` when interceptors, upload progress, or cancellation are really needed. |
| Native calls | `pigeon` | Typed messages. Raw method channels only in code that already has them. |
| Lints | `flutter_lints` | Plus the additions in `flutter-structure` S8. |
| Desktop window control | `window_manager` | Only when the app needs it. |

## Lowest supported OS versions

Flutter's own floor, checked against Flutter 3.50. Going lower is not possible. Going higher drops users, so state the reason.

| Platform | Default floor | Where it is set |
|---|---|---|
| Android | API 24 (Android 7) | `flutter.minSdkVersion` in `android/app/build.gradle.kts` |
| iOS | 15.0 | `IPHONEOS_DEPLOYMENT_TARGET` |
| macOS | 12.0 | `MACOSX_DEPLOYMENT_TARGET` |
| Windows | 10 | MSIX manifest |
| Linux | Ubuntu 20.04 LTS, Debian 10 | The machine the release is built on |

Native SwiftUI apps: iOS 17 and macOS 14, because Observation (`@Observable`) needs them.

## Layout

Widths are of the **window**, in logical pixels, never of the device.

| Class | Width | Usual navigation |
|---|---|---|
| Compact | under 600 | Bottom bar |
| Medium | 600–839 | Rail |
| Expanded | 840–1199 | Rail or side panel, two panes |
| Large | 1200–1599 | Side panel, two panes |
| Extra large | 1600 and up | As Large, with a maximum content width |

| Setting | Default | Notes |
|---|---|---|
| Widths tested | 360, 700, 1280 | One in each main class. |
| Desktop minimum window size | 480 × 600 | Raise it only if the layout truly cannot work there. |

## Accessibility

| Setting | Default | Notes |
|---|---|---|
| Target | WCAG 2.2 AA, applied to apps | W3C's guidance for applying WCAG 2.2 to mobile is still a draft note, so the platform guidelines below fill the gaps. |
| Touch target, Android | 48 × 48 dp | `androidTapTargetGuideline` |
| Touch target, iOS | 44 × 44 pt | `iOSTapTargetGuideline`. Apple's absolute minimum is 28 × 28 pt. |
| Pointer target, macOS | 28 × 28 pt | Apple's absolute minimum is 20 × 20 pt. |
| Text scales tested | 1.0, 1.3, 2.0 | Apple asks for enlargement of at least 200%. |
| Text contrast | 4.5:1, or 3:1 from 18 pt or bold | Checked in light and dark themes. |

## Network and background work

| Setting | Default | Notes |
|---|---|---|
| Request timeout | 15 s | That a timeout exists is HARD (`flutter-structure` H8). Uploads need longer. |
| Automatic retries | 3, exponential backoff with jitter | Only for requests that are safe to repeat. |
| Move work off the UI thread | above about 8 ms | A frame is 16 ms at 60 Hz and 8 ms at 120 Hz. |
