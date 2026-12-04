# Archived: DPDP compliance rule (India)

Removed from the pack on 2026-12-04. Nothing in this folder is loaded by any agent, synced, or validated.

**Out of date.** Last verified 2026-07-26; its 90-day review was due 2026-10-24. The DPDP Rules 2025 commence in stages, and at least Rule 4 (one year after publication on 14 Nov 2025) has come into force since the last check. Re-verify against MeitY, the Gazette of India and India Code before using any of it.

## Contents

- `rule/dpdp-compliance.md` — the rule (was `.agents/rules/compliance/`)
- `skill/SKILL.md`, `skill/reference.md` — the skill and its 51 KB reference (was `.agents/skills/dpdp-compliance/`)
- `freshness-entry.json` — its entry from `.agents/config/freshness.json`
- `manifest-entries.json` — its rule and skill entries from `.agents/manifest.json`

## Restoring

1. Move `rule/dpdp-compliance.md` back to `.agents/rules/compliance/` and `skill/*` to `.agents/skills/dpdp-compliance/`.
2. Add the entries in `manifest-entries.json` back to `.agents/manifest.json`, and `freshness-entry.json` back to the `entries` list in `.agents/config/freshness.json`, with an updated `last_verified`.
3. Narrow the rule's globs. Its old globs matched almost every source file, so it loaded on edits that had nothing to do with personal data.
4. Run `.agents/scripts/sync.sh` and `.agents/scripts/validate.sh`.
