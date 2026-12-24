---
id: app-ui-standards
title: App UI Standards
scope: glob
globs: ["**/*.dart", "**/*.swift"]
category: app
version: 1.0.0
updated: 2026-12-24
freshness: tracked
---

# App UI Standards

The quality floor for every screen, on phone, tablet and desktop. Checklist: `.agents/skills/app-ui/reference.md`. Numbers (sizes, widths, text scales): `.agents/config/defaults.md`.

## Decision order

When goals compete, the earlier one wins:

1. Correctness and data safety
2. Accessibility
3. Consistency with the rest of the product
4. The conventions of the platform the user is on
5. Speed of completing the task
6. Behaviour across window sizes
7. Visual quality
8. Novelty

## Hard rules

- **[H1]** Every screen that loads data handles loading, empty, error, and success. An error offers a way to recover.
- **[H2]** Losing the network is a normal state, not a crash or an endless spinner. Data already on screen stays there, marked as possibly out of date.
- **[H3]** Every interactive element has a name, a role, and a state that a screen reader announces. An icon-only button always has a label.
- **[H4]** Text follows the system text size. Never clamp or ignore it. At the largest tested scale nothing is cut off or overlapping.
- **[H5]** Touch targets and contrast meet the values in `defaults.md`. Colour is never the only carrier of meaning.
- **[H6]** On desktop, and on tablets with a keyboard, everything works without a mouse or touch: visible focus, sensible tab order, Escape closes what was opened.
- **[H7]** Layout is chosen from the space available, never from the device type, OS, or orientation. No overflow at any window size the app allows.
- **[H8]** Content stays clear of notches, system bars, and the on-screen keyboard. The focused field is always visible.
- **[H9]** An action that sends, pays, or deletes cannot fire twice from a double tap, and shows that it is in progress.
- **[H10]** What the user typed survives rotation, resizing, a trip to another app, and a failed submit.
- **[H11]** Respect the system's reduce-motion setting. Essential information never depends on an animation or a gesture alone.
- **[H12]** User-facing text comes from the localisation files. Dates, numbers, and currency are formatted for the locale.

## Soft defaults

- **[S1]** Compose from the project's existing components and theme before creating a new one.
- **[S2]** Colours, spacing, and text styles come from the theme, not from literals in a screen.
- **[S3]** Support light and dark themes from the first screen. Adding dark later touches every file.
- **[S4]** Use the platform's own pickers, share sheet, and permission prompts rather than imitations.
- **[S5]** Prefer undo to a confirmation dialog. Keep dialogs for what cannot be undone.
- **[S6]** On desktop, add what a pointer user expects: hover feedback, tooltips on icon buttons, right-click menus, selectable text.
- **[S7]** Build lists lazily. Show the structure of the page while it loads when the wait is noticeable.
- **[S8]** Lay out with start and end rather than left and right, so right-to-left languages work.

## Interaction with other rules

`ui-redesign` supplies taste. None of it may override a hard rule here. Platform behaviour outside the UI (lifecycle, permissions, windows) is in `mobile-platforms` and `desktop-platforms`.
