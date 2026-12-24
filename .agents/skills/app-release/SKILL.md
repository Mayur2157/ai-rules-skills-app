---
name: app-release
description: Prepare, sign, package and submit an app for the App Store, Google Play, Microsoft Store, or direct download on Windows, Linux and macOS. Use when setting up signing, bumping a version, preparing a store submission, packaging a desktop app, or handling a rejected release.
---

# App Release

Binding rules: `app-security` H9 (signing keys), `mobile-platforms`, `desktop-platforms`. Store requirements, commands, and packaging options: `reference.md` in this folder.

**Store requirements change several times a year.** Run `.agents/scripts/check-freshness.sh` first. If `store-policies` is overdue, check the official pages before relying on the reference, and say so.

**Uploading, submitting, or publishing is a consequential action.** Prepare everything, then get an explicit go-ahead for that release. Never create or replace a signing key without asking.

## Sequence

1. **Decide the release.** Version, platforms, what changed, who gets it first.
2. **Set the version** in `pubspec.yaml` as `name+build`. The build number goes up for every upload, including rejected ones.
3. **Check the requirements** in `reference.md` for each store.
4. **Check the declarations.** Permissions, privacy answers, and privacy manifest match what the app and its plugins really do.
5. **Build in release mode** from a clean, committed state, with symbols saved for this exact build.
6. **Test the release build itself** on a real device or a clean computer: install, update from the previous version with real data, sign in, the main journey, offline.
7. **Release in stages.** Internal testers, then a small share, then everyone. Watch crashes between steps.
8. **Record** the version, commit, where the symbols are, and what was not tested.

## Before the first release

- App ID and name are final; the ID cannot change later
- Developer accounts exist. Verification can take days, and Google Play may require a testing period first
- The Android upload key is backed up in two places, and Play App Signing is on
- Privacy policy address, support contact, and account deletion work
- Reviewers get a working test account if there is a login
- Crash reporting is seen receiving a test crash from a release build

## If something goes wrong

- **Rejected:** read the exact guideline, fix that, and reply in the review thread. Do not resubmit unchanged.
- **Bad release:** stop the rollout first, then fix forward with a higher build number. Stores do not let users go back to an old version.
- **Data-breaking change:** once users have migrated their data, an older version may not open it. Test the migration before release, because there is no undo afterwards.
