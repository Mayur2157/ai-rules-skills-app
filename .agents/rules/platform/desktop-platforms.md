---
id: desktop-platforms
title: Desktop Platforms
scope: glob
globs: ["**/windows/**", "**/linux/**", "**/macos/**"]
category: platform
version: 1.0.0
updated: 2026-12-24
freshness: tracked
---

# Desktop Platforms

Windows, Linux and macOS. A desktop app is not a large phone app: windows are resized, several can be open, files belong to the user, and the keyboard comes first. Packaging and signing: `.agents/skills/app-release/SKILL.md`.

## Hard rules

- **[H1]** The window has a sensible minimum size, can be resized freely above it, and works at 100% to 200% display scaling and when moved between monitors.
- **[H2]** Closing the window or quitting never loses unsaved work. Ask, or save automatically.
- **[H3]** Files go where the platform expects: `path_provider` in Flutter, never a hardcoded path and never the install folder, which is often read-only. On Linux, follow `XDG_CONFIG_HOME`, `XDG_DATA_HOME`, and `XDG_CACHE_HOME`.
- **[H4]** Save the user's files safely: write to a temporary file, then rename it over the original. A crash halfway must not destroy the old version.
- **[H5]** On macOS, each entitlement is in **both** `DebugProfile.entitlements` and `Release.entitlements`. Flutter's release template has only the sandbox, so without `com.apple.security.network.client` a release build cannot reach the network.
- **[H6]** Under the macOS sandbox, Flatpak, or Snap, reach user files through the system file dialog, and store a security-scoped bookmark if macOS must reopen them later.
- **[H7]** Standard shortcuts work and use the platform's own modifier: Command on macOS, Control elsewhere. macOS has a real menu bar with Settings, Edit, Window, and Quit.
- **[H8]** Two copies of the app never corrupt shared data. Allow one instance and pass new files or links to it, or lock the data.
- **[H9]** An updater accepts only packages whose signature it has checked, delivered over HTTPS.
- **[H10]** The app runs without administrator rights. Ask for more only for the single step that needs it.
- **[H11]** A release is tested on a clean machine without developer tools. Missing runtime libraries appear only there.

## Soft defaults

- **[S1]** Remember window size and position, and check on start that the position is still on a connected screen.
- **[S2]** Support drag and drop, multiple selection, and right-click menus where the content suggests them.
- **[S3]** Closing the last window quits on Windows and Linux. On macOS, follow what similar apps do.
- **[S4]** Do not stay in the tray or start at login unless the user turned it on.
- **[S5]** Confirm plugin support per desktop platform early; many plugins cover mobile only.
- **[S6]** Test Linux on both Wayland and X11, and on the oldest supported distribution.

## Interaction with other rules

Keyboard access and layout by window size are hard in `app-ui-standards` [H6] and [H7]. Update signing also falls under `app-security` [H9].
