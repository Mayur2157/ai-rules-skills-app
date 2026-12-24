<!-- freshness: tracked · register entry `store-policies` in .agents/config/freshness.json -->

> Checked against the official pages on 2026-12-24. Requirements change several times a year: confirm on the linked page before a submission.

# App Release — Reference

## 1. Google Play

| Requirement | Detail |
|---|---|
| Target API level | New apps and updates: **API 36** or higher, since 31 August 2026. An existing app needs API 35 or higher to stay visible to new users on newer Android versions. |
| 16 KB memory pages | Required for apps with native code targeting API 35 and higher. From 1 February 2027, updates without support cannot be released. Flutter apps contain native code, so check every plugin. |
| New personal accounts | Created after 13 November 2023: a closed test with at least 12 testers, opted in for 14 days without a break, before production access. |
| Account deletion | An app that creates accounts needs deletion inside the app **and** a web link to request it. |
| Data safety form | Required, including the data deletion questions. It covers what plugins collect too. |
| Format | App Bundle (`.aab`), with Play App Signing. |

Pages: [target API level](https://developer.android.com/google/play/requirements/target-sdk) · [page sizes](https://developer.android.com/guide/practices/page-sizes) · [testing](https://support.google.com/googleplay/android-developer/answer/14151465) · [account deletion](https://support.google.com/googleplay/android-developer/answer/13327111)

```sh
flutter build appbundle --release --obfuscate --split-debug-info=build/symbols/<version>
```

`android/key.properties` and the keystore are in `.gitignore`. Flutter's template signs release builds with the **debug** key until a signing config is added, and Play rejects those.

## 2. App Store (iOS)

| Requirement | Detail |
|---|---|
| Build tools | Xcode 26 or later with the iOS 26 SDK, since 28 April 2026. |
| Lowest target | iOS 13 or later, since 9 September 2026. Flutter's floor of iOS 15 already meets it. |
| Privacy manifest | `PrivacyInfo.xcprivacy` declares collected data and the reason for each "required reason" API. Uploads that use such an API without a reason are refused. Plugins bring their own. |
| Account deletion | Offered inside the app if accounts can be created there (guideline 5.1.1(v)). |
| Sign-in | An app with Google, Facebook, or similar sign-in also offers an equivalent private option, such as Sign in with Apple. Exceptions exist (4.8). |
| Payments | Digital goods and features use in-app purchase, with a restore button (3.1.1). Rules differ by country; read the current text. |
| Login wall | No sign-in required for features that do not need an account. |
| Downloaded code | An app must not download code that changes its features (2.5.2). |

Pages: [upcoming requirements](https://developer.apple.com/news/upcoming-requirements/) · [review guidelines](https://developer.apple.com/app-store/review/guidelines/) · [required reason APIs](https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api)

```sh
flutter build ipa --release --obfuscate --split-debug-info=build/symbols/<version>
```

Test through TestFlight before submitting. Push notifications, universal links, and purchases need checking in that build, not only in a debug run.

## 3. macOS

| Route | Needs |
|---|---|
| Mac App Store | App Sandbox, Mac App Store certificates, App Review. No separate notarization. |
| Direct download | **Developer ID** certificate, Hardened Runtime, a secure timestamp, no `get-task-allow`, then **notarization**. |

Direct download, after building and signing:

```sh
xcrun notarytool submit MyApp.dmg --keychain-profile "<profile>" --wait
xcrun stapler staple MyApp.dmg
spctl --assess --type open --context context:primary-signature --verbose MyApp.dmg
```

Sign everything inside the app as well as the app itself. Test by downloading the file through a browser on another Mac; a locally copied file skips the check users will meet. Page: [notarizing](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution)

## 4. Windows

| Route | Signing | What users see |
|---|---|---|
| Microsoft Store (MSIX) | The Store signs it, free | No warning |
| MSIX download | **Required**, by a certificate the computer trusts | A warning until reputation builds |
| Installer or zip | Strongly advised | A SmartScreen warning until reputation builds |

- An expensive EV certificate **no longer** avoids the SmartScreen warning. Reputation takes several weeks and hundreds of clean installs, and carries over between versions only when signed with the same certificate.
- Azure Artifact Signing (formerly Trusted Signing) costs about $10 a month. It is limited to organisations in the USA, Canada, EU, and UK, and to individuals in the USA and Canada. Elsewhere, use the Store or a certificate from a CA.
- Always add a timestamp. Without one, the package stops installing when the certificate expires.
- The `msix` package builds an MSIX from a Flutter app. An installer must also include the Visual C++ runtime files.

Pages: [MSIX signing](https://learn.microsoft.com/en-us/windows/msix/package/signing-package-overview) · [SmartScreen](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation)

## 5. Linux

| Format | Choose it for | Mind |
|---|---|---|
| Flatpak (Flathub) | Most desktop distributions | Sandboxed; ask for few permissions |
| Snap | Ubuntu | Strict confinement; access comes from declared plugs |
| AppImage | One file, nothing to install | No updates unless you add them |
| `.deb` / `.rpm` | Company computers, own repository | One build per distribution family |

Build on the **oldest** distribution you support, because a program built on a newer one may not start on an older one. Include a `.desktop` file, icons, and a list of needed system libraries. Page: [Flutter on Linux](https://docs.flutter.dev/deployment/linux)

## 6. Release checklist

- [ ] Version name and build number raised; the commit is tagged
- [ ] Release build installed and used on a real device or clean computer, per platform
- [ ] Updated from the previous public version with existing data
- [ ] Permissions, privacy answers, and privacy manifest match this build
- [ ] No test server addresses, debug menus, or extra logging
- [ ] Symbols saved, and a test crash is readable in the crash reporter
- [ ] Store text and screenshots show the current app
- [ ] Reviewer account works today
- [ ] Rollout percentage chosen, and someone is watching crashes
- [ ] Platforms not built or not tested are listed
