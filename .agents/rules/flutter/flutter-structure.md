---
id: flutter-structure
title: Flutter Structure
scope: glob
globs: ["**/*.dart", "**/pubspec.yaml", "**/analysis_options.yaml"]
category: flutter
version: 1.0.0
updated: 2026-12-24
freshness: tracked
---

# Flutter Structure

How Dart and Flutter code is organised, so that it can be tested and does not leak, freeze, or crash. Working examples: `.agents/skills/flutter-apps/reference.md`.

## Hard rules

- **[H1]** Widgets draw state and forward user actions. No network call, database query, or business decision in a widget.
- **[H2]** Data reaches the UI through a repository. Only a repository talks to HTTP, the database, or a plugin, directly or through a service class.
- **[H3]** `build` has no side effects: no requests, no navigation, no controller creation, no writes to state.
- **[H4]** After an `await`, check `context.mounted` (or `mounted`, or `ref.mounted`) before using the context, `setState`, or `ref`.
- **[H5]** Whatever is created is released: controllers, focus nodes, stream subscriptions, timers, and listeners are disposed by the object that made them.
- **[H6]** No blocking work on the UI thread. Large parsing, image work, and encryption run in an isolate (`Isolate.run`).
- **[H7]** Failures are typed. Convert plugin and HTTP exceptions at the repository boundary. Never an empty `catch`, and never show an exception's text to the user.
- **[H8]** Every network call has a timeout. Automatic retry only for requests that are safe to repeat.
- **[H9]** Models are immutable, and data from outside is parsed into a model at the edge. No `Map<String, dynamic>` or `dynamic` travels into the app.
- **[H10]** No `!` on a value that can be null at runtime, and no `late` field that can be read before it is set.
- **[H11]** A `Future` is awaited, returned, or explicitly passed to `unawaited` with its errors handled.
- **[H12]** Platform differences sit behind one interface, not in `Platform.isX` checks spread through widgets. Before adding a plugin, confirm it supports every platform the app ships on.
- **[H13]** `flutter analyze` reports nothing and `flutter test` passes before work is called done. `pubspec.lock` is committed for an app.
- **[H14]** One design library per app. From Flutter 3.50, Material and Cupertino widgets come from `package:material_ui` and `package:cupertino_ui`; `package:flutter/material.dart` and `cupertino.dart` are deprecated. Their types do not mix, and a mixed screen can pass in debug and crash in release. An app still on the old imports migrates in one separate change, not file by file.

## Soft defaults

- **[S1]** Organise by feature, with `data`, `domain` (only when it earns its place), and `ui` inside. Shared code in `core`.
- **[S2]** Packages for state, navigation, storage, and HTTP: see `defaults.md`. An existing project's choices win.
- **[S3]** Prefer `const` constructors, and small widget classes over methods that return widgets.
- **[S4]** Watch the smallest piece of state a widget needs, so unrelated changes do not rebuild it.
- **[S5]** Use `ListView.builder` or slivers for lists of unknown length, and decode images near the size they are shown.
- **[S6]** Use `MediaQuery.sizeOf` for the window and `LayoutBuilder` for the space a widget has, not `MediaQuery.of`.
- **[S7]** Use sealed classes and exhaustive `switch` for states, so a new state is a compile error until it is handled.
- **[S8]** Add to `flutter_lints`: `unawaited_futures`, `cancel_subscriptions`, `close_sinks`, and `strict-casts`.
- **[S9]** Test view models and repositories with fakes, key screens with widget tests, and one or two critical journeys with integration tests.

## Interaction with other rules

`minimal-change` S1 still holds: [H2] asks for a repository, not for an interface, a use case, and a mapper around every call. Add a layer when it has a second user or a test needs it.
