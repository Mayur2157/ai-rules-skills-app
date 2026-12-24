---
name: flutter-apps
description: Build and review Flutter apps for Android, iOS, Windows, Linux and macOS, covering project structure, state, storage, offline use, native code, performance, and testing. Use when writing or reviewing Dart or Flutter code, adding a plugin, or adding a platform to an app.
---

# Flutter Apps

This skill is the index and the reasoning. The binding rules load by file path:

| Rule | Covers |
|---|---|
| `flutter/flutter-structure` | Layers, async safety, disposal, errors, tests |
| `app/app-ui-standards` | States, accessibility, layout, forms |
| `app/app-security` | Secrets, storage, network, outside input |
| `platform/mobile-platforms` | Lifecycle, permissions, Android and iOS behaviour |
| `platform/desktop-platforms` | Windows, files, shortcuts, sandboxing |

Package choices and numbers: `.agents/config/defaults.md`. Working code: `reference.md` in this folder; load the section you need.

## Which computer can build what

| Target | Windows PC | Linux PC | Mac |
|---|---|---|---|
| Android | Yes | Yes | Yes |
| iOS | No | No | Yes, with Xcode |
| macOS | No | No | Yes, with Xcode |
| Windows | Yes, with Visual Studio C++ tools | No | No |
| Linux | No (WSL counts as Linux) | Yes | No |

Run `flutter doctor` before promising a build. **If a target cannot be built here, report it as not built and not tested** (`code-verification` H2). `flutter analyze` passing says nothing about native code, entitlements, or signing. Suggest a CI job or a Mac for the rest.

## What changed recently

Older examples and memory are wrong about these. Check `flutter --version` and the project's imports first.

- **Material and Cupertino are now packages** (`material_ui`, `cupertino_ui`). See `flutter-structure` H14, and `reference.md` section 12 for migrating.
- **Swift Package Manager is on by default** for iOS and macOS since Flutter 3.44. CocoaPods is only a fallback for plugins without support, and its registry no longer accepts new versions since 2 December 2026.
- **Riverpod 3 retries failed providers** on its own.
- **Android 16 (API 36)** removes the opt-out from edge-to-edge and ignores orientation locks on large screens. See `mobile-platforms`.

## Starting an app

1. Confirm the target platforms, and create only those: `flutter create --platforms=android,ios,windows --org com.example my_app`. A platform can be added later; an unused folder is upkeep.
2. Choose the app ID carefully. It cannot change after the first store release.
3. Set lints, theme, localisation, and error reporting before the first feature.
4. Build one thin feature end to end, on every target platform, before building wide.

## Adding a feature

1. Read a similar feature in the project and follow its shape.
2. Write the model and repository first, with typed failures.
3. Write the view model, and test it with a fake repository.
4. Build the screen with all its states (`app-ui`).
5. Test on each platform available. Name the ones that were not.

## Adding a plugin

Check, in this order: does Flutter or Dart already do it; does it support **every** target platform; is the publisher verified and the package maintained; does it use `material_ui` if it draws widgets; which permissions and native libraries does it bring; what are the known advisories (`code-verification` H4). After adding, do a release build, not only a debug run.

## Failure modes to design for

- The app is killed in the background, and work not yet saved is lost
- An `await` finishes after the screen is gone
- A failed refresh hides good data
- A token expires, and ten requests all try to refresh it at once
- A database migration fails on a real user's old data
- Debug works and release does not: missing permission, missing entitlement, code shrinking
- A plugin silently does nothing on desktop
