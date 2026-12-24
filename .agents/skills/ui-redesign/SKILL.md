---
name: ui-redesign
description: Raise the visual and interaction quality of an existing Flutter or SwiftUI app without breaking it or changing its stack. Use when asked to redesign, polish, or modernise an app's UI, or to audit it for generic AI-generated design patterns.
---

# UI Redesign

Binding rules: `.agents/rules/app/ui-redesign.md`. The hard rules there protect function and accessibility; everything aesthetic is soft.

## Before changing anything

- What theme, component library, and navigation does the app have? You are working inside them.
- Which patterns do users already rely on? Breaking one screen's convention makes the whole app harder to learn.
- Is this a polish pass or a deliberate overhaul? That decides how much consistency you may spend.
- What does the user actually dislike? "Make it better" is not a brief. Get one concrete example, and a screenshot of each platform.

## Audit order

1. **Function:** anything broken, dead, or placeholder. These are defects; fix them first.
2. **Accessibility:** missing labels, clipped large text, contrast, small targets, no keyboard path.
3. **States:** loading, empty, error, offline, pressed, focused, disabled.
4. **Platform fit:** back behaviour, system bars, pickers, menus, and window resizing on desktop.
5. **Structure:** navigation, hierarchy, spacing, use of wide windows.
6. **Craft:** type, rhythm, alignment, density.
7. **Character:** the one thing that makes this product recognisable.

Most of the value is in 1–4. Skipping to 7 produces a prettier broken app.

## On generic design

Generated app UI clusters into recognisable defaults: the untouched Material seed colour, every item in a rounded shadowed card, a gradient header with a greeting and avatar, a grid of pastel icon tiles, a floating button on every screen.

None of these is bad. They are *unchosen*. Where the brief leaves freedom, spend it deliberately. Where the brief gives a direction, follow it exactly. Take the choices from the product's own subject, vocabulary, and materials.

## Working method

Two passes. First a compact plan: 4–6 named colour roles for light and dark, one or two typefaces with a type scale, shape and spacing scales, the navigation for each window class, and one signature element. Check it against the brief. If part of it would suit any similar app, change it and say what you changed.

Then build to the plan. Start with the theme, because it moves every screen at once and shows what still uses literal values. Then go screen by screen in small reviewable steps, verifying function after each.

Compare before and after on every platform the app ships on, in both themes, and at the largest text scale.

## Copy

Name things by what the user controls, not by how the system is built. A button says what happens when it is pressed, and keeps that name through the whole flow. Errors explain what went wrong and how to fix it. An empty state is an invitation to act, not an apology. Buttons need room for longer languages.
