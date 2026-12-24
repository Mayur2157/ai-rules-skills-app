---
name: app-ui
description: Build and review app screens for phone, tablet and desktop against a quality floor covering states, offline use, accessibility, text scaling, keyboard use, window sizes, and forms. Use when building screens, forms, or components in Flutter or SwiftUI, or when reviewing UI before shipping.
---

# App UI

Binding rules: `.agents/rules/app/app-ui-standards.md`, including the decision order. Full checklist: `reference.md` in this folder. Load it when reviewing, or when you need the detail.

## Build sequence

1. **Understand the task the screen serves.** What is the user trying to finish, and where are they: walking with one hand free, or at a desk with a keyboard?
2. **Check what exists.** Theme, components, established patterns. Compose before you create.
3. **List the states before the layout.** Loading, empty, error, success, offline with old data, permission refused. Design the failure path together with the happy path.
4. **Choose the layout by window class** (`defaults.md`), starting with compact. Decide what a wider window adds: a second pane, not wider text fields.
5. **Name everything for a screen reader** while building it. Labels added afterwards are the ones that get missed.
6. **Handle the interruptions.** Double tap, app hidden halfway, rotation, network lost, session expired.
7. **Verify.** Largest text scale, narrowest and widest window, dark theme, keyboard only on desktop, a screen reader pass on key screens.

## Review pass

Walk `reference.md` in order and report findings by rule ID. A finding against a hard rule is a defect. A finding against a soft default is a suggestion, and is labelled as one.

## Common failures worth checking first

- A spinner that never ends when the network is lost
- A failed refresh that replaces good data with an error page
- An icon button with no label
- Text cut off at a large text size, usually from a fixed height
- A form field hidden behind the keyboard
- A submit button that sends twice
- `Platform.isIOS` or a device check deciding the layout
- A phone layout stretched across a desktop window
- Input lost after rotation or a trip to another app
