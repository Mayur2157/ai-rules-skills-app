---
id: swift-structure
title: Swift Structure
scope: glob
globs: ["**/*.swift"]
category: apple
version: 1.0.0
updated: 2026-12-24
freshness: none
---

# Swift Structure

For native Swift: the Apple side of a Flutter app, app extensions and widgets, and fully native SwiftUI apps. Working examples: `.agents/skills/swift-apps/reference.md`.

## Hard rules

- **[H1]** No `!`, `try!`, or `as!` on anything that can fail at runtime. Unwrap with `guard let` or `if let` and handle the other case.
- **[H2]** UI state is read and changed only on the main actor. Mark UI-facing types `@MainActor` instead of scattering `DispatchQueue.main.async`.
- **[H3]** Never block the main thread: no synchronous network or large file work, and no semaphore waiting for async code.
- **[H4]** Do not silence the concurrency checker. `@unchecked Sendable` and `nonisolated(unsafe)` need a comment naming what makes them safe.
- **[H5]** A stored escaping closure, delegate, timer, or observer does not keep its owner alive. Use `weak` where the owner holds it back.
- **[H6]** Work started for a screen is cancelled when the screen goes away. Cancellation is not shown to the user as an error.
- **[H7]** Errors are typed and handled or passed on. No empty `catch`, and no `try?` that hides a failure the user should know about.
- **[H8]** Use `@available` or `if #available` for any API newer than the deployment target, with a working path for older systems.
- **[H9]** In a Flutter app, every call from Dart gets exactly one reply on every path, including errors, and calls into Dart happen on the main thread.
- **[H10]** The project builds without new warnings and its tests pass before work is called done. If there was no Mac to build on, say so (`code-verification` H2).

## Soft defaults

- **[S1]** SwiftUI first. Use UIKit or AppKit where SwiftUI lacks the feature, wrapped in a representable.
- **[S2]** Models use `@Observable` from iOS 17 and macOS 14. Below that, use `ObservableObject` with `@StateObject`.
- **[S3]** `@State` for what a view owns, a plain property for what it reads, `@Bindable` for what it edits, `@Environment` for what is shared widely.
- **[S4]** Prefer `async`/`await` and `.task` to completion handlers and Combine in new code.
- **[S5]** Prefer structs. Use a class for identity or shared mutable state, and mark it `final`.
- **[S6]** Swift Package Manager for dependencies. CocoaPods only where a needed dependency has nothing else; its registry stopped accepting updates in December 2026.
- **[S7]** Use the Swift 6 language mode in new targets, with main-actor isolation as the default for app code.
- **[S8]** Keep view bodies short, and move logic to the model where it can be tested.
- **[S9]** Use Swift Testing for new unit tests and XCTest for UI tests.

## Interaction with other rules

In a Flutter app, Swift does only what Dart cannot: product logic stays in Dart, so it is written and tested once. Do not edit files under `Flutter/ephemeral` or `GeneratedPluginRegistrant.swift`; they are regenerated.
