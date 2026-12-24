---
name: swift-apps
description: Write and review native Swift, including the iOS and macOS side of a Flutter app, widgets and app extensions, and fully native SwiftUI apps. Use when touching Swift code, adding an Apple-only feature, or deciding whether a feature needs native code.
---

# Swift Apps

Binding rules: `.agents/rules/apple/swift-structure.md`, plus `app-ui-standards`, `app-security`, and the platform rules. Working code: `reference.md` in this folder.

## Does this need Swift at all?

| Need | Use |
|---|---|
| Ordinary screens and logic in a Flutter app | Dart |
| A system feature with a maintained plugin | The plugin |
| A system feature without one | A small Swift handler defined with Pigeon |
| Home Screen widget, Live Activity, share or notification extension | A Swift extension target. Flutter cannot draw these. |
| An app only for Apple devices that leans on the newest system features | A native SwiftUI app |

## Inside a Flutter app

1. Define the call in a Pigeon file: typed arguments, typed result, asynchronous.
2. Implement it in a small Swift class that does one job. Product decisions stay in Dart.
3. Reply exactly once on every path. A forgotten reply leaves the Dart `Future` waiting forever.
4. An extension runs as a separate process. Share data through an App Group container, and share secrets through a shared Keychain group.
5. Handle the same call on Android and desktop, or return a clear "not supported" that the UI handles.

## A native SwiftUI app

1. Choose the deployment target first (`defaults.md`). It decides whether Observation is available.
2. Put views, models, and services in separate folders, by feature. Views draw; models decide; services talk to the outside.
3. One `NavigationStack` or `NavigationSplitView` per window, driven by data rather than scattered links.
4. Support Dynamic Type, dark mode, and VoiceOver from the first screen.
5. On macOS, add menus, Settings, keyboard shortcuts, and several windows where they fit. A stretched iPad app feels wrong on a Mac.

## Verifying

Building and testing need a Mac with Xcode. On another computer, Swift can be written and read but **not** compiled: say so, and list what must be checked on a Mac. With a Mac, build for a device as well as the simulator, run the tests, and use Instruments for leaks when closures or delegates changed.

## Failure modes to design for

- A closure keeps a screen alive after it closes
- An update to the UI from a background thread
- A cancelled request shown as an error when the user simply left the screen
- A feature that works in the simulator but lacks its capability or usage description on a device
- A `Task` that outlives the screen it was started for
