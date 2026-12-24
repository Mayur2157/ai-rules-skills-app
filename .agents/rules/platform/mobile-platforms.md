---
id: mobile-platforms
title: Mobile Platforms
scope: glob
globs: ["**/android/**", "**/ios/**"]
category: platform
version: 1.0.0
updated: 2026-12-24
freshness: tracked
---

# Mobile Platforms

Android and iOS behaviour that a Flutter or native app must respect. Store requirements change: check the `store-policies` entry in `.agents/config/freshness.json`, and see `.agents/skills/app-release/reference.md`.

## Hard rules

- **[H1]** The system can end the app at any moment once it is in the background, without telling it. Save what matters when the app is hidden, not when it closes.
- **[H2]** Ask for a permission when the user reaches the feature that needs it, never all at launch. The app stays useful after a refusal, and after a permanent refusal it points to Settings.
- **[H3]** Every iOS permission has a usage description that says what the user gains. A missing one crashes the app; a vague one is rejected.
- **[H4]** Each permission an Android release needs is in `android/app/src/main/AndroidManifest.xml`. Flutter's template puts `INTERNET` only in the debug and profile manifests, so a release build can fail to connect when debug works.
- **[H5]** Background work uses the platform's scheduler (WorkManager, BGTaskScheduler) and can be interrupted, repeated, or delayed without harm.
- **[H6]** Android back and iOS swipe-back always work, and never silently discard the user's input. With target API 36, `onBackPressed` is no longer called; use `PopScope` in Flutter or the back callbacks in Kotlin.
- **[H7]** Android draws edge to edge from target API 36 with no opt-out. Handle the system bar insets on every screen.
- **[H8]** With target API 36, orientation and resizing limits are ignored on screens 600 dp and wider. Every screen works in both orientations and in split screen.
- **[H9]** A native handler never blocks the main thread, always answers, and checks its arguments. In Kotlin, tie coroutines to a scope that is cancelled when the plugin detaches.
- **[H10]** Native libraries support 16 KB memory pages. Check this again when a plugin with native code is added.
- **[H11]** A release build is tested on a real device before shipping. Code shrinking, signing, and permissions behave differently from debug.

## Soft defaults

- **[S1]** Leave the minimum OS version at the Flutter default in `defaults.md` until a feature needs more.
- **[S2]** Define native calls with Pigeon, so both sides are checked by the compiler.
- **[S3]** Explain a permission in your own screen before the system prompt when the reason is not obvious. iOS asks only once.
- **[S4]** Keep versions and SDK levels in one place: `pubspec.yaml` for the app version, Gradle and Xcode settings for the rest.
- **[S5]** Let the user turn notifications off by category, using Android channels.
- **[S6]** Test on a slow, older Android phone. It shows problems a new device hides.

## Interaction with other rules

`app-security` H8 decides which permissions are allowed at all; this rule covers how they are requested.
