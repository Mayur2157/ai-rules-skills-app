---
id: ui-redesign
title: UI Redesign
scope: glob
globs: ["**/*.dart", "**/*.swift"]
category: app
version: 1.0.0
updated: 2026-12-24
freshness: none
---

# UI Redesign

Raising the quality of an existing app's UI without breaking it. Full procedure: `.agents/skills/ui-redesign/SKILL.md`.

Applies to a request to redesign, polish, or improve look and feel. It does not apply to ordinary feature work.

## Hard rules

These are hard because violating them ships a defect, not a taste disagreement.

- **[H1]** Do not break existing functionality. Verify after each change.
- **[H2]** Work within the existing stack. Do not change the framework, state management, navigation, or component library as part of a visual pass.
- **[H3]** No placeholder content in a shipped screen: no Lorem Ipsum, invented testimonials, fake avatars, or buttons that do nothing.
- **[H4]** Never remove a screen reader label, a focus indicator, or a keyboard path to get a cleaner look.
- **[H5]** Preserve contrast, text scaling, and target sizes. A restyled screen still meets `app-ui-standards` [H4] and [H5].
- **[H6]** Every interactive element keeps its full set of states: normal, pressed, focused, disabled, loading, and hovered on desktop.
- **[H7]** Prefer small reviewable improvements to a rewrite. Do not rewrite a working screen to change its appearance.
- **[H8]** Never override a system gesture or control the user relies on: back, swipe back, pull to refresh, window buttons, standard shortcuts.

## Soft defaults

**Every item below is a preference.** They exist to interrupt autopilot, not to ban patterns. If the pattern is right for this product, use it and say why in one line.

- **[S1]** Do not ship the framework's untouched starter theme. Decide the colours, type, and shape on purpose.
- **[S2]** Do not put every item in a rounded card with a shadow. Spacing and dividers often do the job with less noise.
- **[S3]** Do not default to a floating action button. Use one only when a single action clearly leads the screen.
- **[S4]** Do not hide main destinations in a drawer when they fit in a bar or rail.
- **[S5]** Do not stretch a phone layout across a desktop window. Limit line length and use the space for a second pane.
- **[S6]** Do not force one platform's look on another. Follow the brand for identity and the platform for behaviour.
- **[S7]** Spend boldness in one place, and keep everything around it quiet.
- **[S8]** Use one type scale and one spacing scale.
- **[S9]** Motion explains a change of place or state. Remove animation that explains nothing.

## Interaction with other rules

Subordinate to `app-ui-standards` in full. When a soft item here conflicts with product consistency, consistency wins unless the user has asked for a deliberate visual break.
