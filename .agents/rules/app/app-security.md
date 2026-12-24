---
id: app-security
title: App Security
scope: glob
globs: ["**/*.dart", "**/*.swift", "**/*.kt", "**/pubspec.yaml", "**/AndroidManifest.xml", "**/*.plist", "**/*.entitlements"]
category: app
version: 1.0.0
updated: 2026-12-24
freshness: none
---

# App Security

An installed app is in the hands of whoever holds the device. Assume its files can be read, its code taken apart, and its traffic watched.

## Hard rules

- **[H1]** No secret ships inside the app: no private API keys, signing keys, or service passwords in code, assets, `--dart-define`, or build config. Obfuscation does not make a secret safe. A call that needs one goes through a server.
- **[H2]** Tokens and credentials live only in the platform's secure store: Keychain, Android Keystore, Windows Credential Manager, or the Linux Secret Service. Never in preferences, a plain file, or an ordinary database.
- **[H3]** All traffic uses HTTPS. Never disable certificate checks, and never add a blanket exception (`usesCleartextTraffic`, `NSAllowsArbitraryLoads`, a `badCertificateCallback` that returns true), including "just for testing" in code that ships.
- **[H4]** The server decides what a user may do and what something costs. A check in the app is for convenience only.
- **[H5]** Everything arriving from outside is untrusted: deep links, push payloads, shared files, clipboard, QR codes, messages from other apps. Validate it before navigating or acting, and never let a link perform a sensitive action without confirmation.
- **[H6]** A WebView loads only an allowed list of HTTPS addresses, and exposes no native bridge to pages you do not control.
- **[H7]** Never log tokens, credentials, or personal data, and never send them to crash reporting or analytics.
- **[H8]** Request only the permissions and entitlements a shipped feature uses. Remove those a plugin adds that you do not need.
- **[H9]** Signing keys, keystores, provisioning profiles, and store credentials are never committed. Losing or leaking one can end your ability to ship updates.
- **[H10]** Sign-out removes tokens, cached personal data, and push registration from the device.
- **[H11]** Database queries are parameterised. File paths built from outside input are checked to stay inside the app's folder.

## Soft defaults

- **[S1]** Sign in through the system browser with OAuth and PKCE, not an embedded WebView.
- **[S2]** Prefer verified links (Universal Links, Android App Links) to custom URL schemes, which any app can claim.
- **[S3]** Turn off or limit Android backup for apps that store secrets; a restored key often cannot be decrypted.
- **[S4]** Hide sensitive screens from the app switcher and screenshots where the content warrants it.
- **[S5]** Build releases with `--obfuscate --split-debug-info`, and keep the symbols, or crash reports become unreadable.
- **[S6]** Do not pin certificates unless there is a tested way to rotate them. A bad pin locks every user out.

## Interaction with other rules

`minimal-change` H4 applies: nothing here is skipped to make a diff smaller. Store privacy declarations are in the `app-release` skill.
