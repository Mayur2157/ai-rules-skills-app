<!-- freshness: tracked · register entry `accessibility` in .agents/config/freshness.json -->

> Sizes and the accessibility target live in `.agents/config/defaults.md`, last checked 2026-12-24. W3C's guidance for applying WCAG 2.2 to mobile was a draft note at that time.

# App UI — Full Checklist

Walk this in order during a review. Items marked with a rule ID are defects when they fail. Unmarked items are suggestions.

## 1. States

- [ ] **[H1]** Loading, empty, error, and success all exist, and each was seen running
- [ ] **[H1]** The empty state says what belongs here and how to add it
- [ ] **[H1]** The error says what happened in plain words and offers a next step
- [ ] **[H2]** With the network off: no crash, no endless spinner, old data stays and is marked
- [ ] **[H2]** Coming back online recovers without restarting the app
- [ ] A failed refresh keeps the data already shown
- [ ] Permission refused looks different from empty

## 2. Screen readers

- [ ] **[H3]** Every control announces name, role, and state (selected, expanded, disabled)
- [ ] **[H3]** Icon-only buttons have a label; decorative images are hidden from the reader
- [ ] Related content is read as one item, not word by word
- [ ] Reading order matches the visual order
- [ ] Changes the user must know about are announced: errors, results loaded
- [ ] Checked with TalkBack or VoiceOver, and Narrator or VoiceOver on desktop

## 3. Text, colour, targets

- [ ] **[H4]** No clipping or overlap at the largest tested text scale
- [ ] **[H5]** Touch targets and contrast meet `defaults.md`, in light and dark themes
- [ ] **[H5]** Nothing is communicated by colour alone
- [ ] Bold text and high contrast settings do not break the layout

## 4. Layout

- [ ] **[H7]** No overflow at each tested width, or at any size between while resizing slowly
- [ ] **[H7]** No layout decision based on device type, OS, or orientation
- [ ] **[H8]** Content clears notches and system bars; the focused field stays above the keyboard
- [ ] Wide windows gain content, and line length stays readable
- [ ] Split screen on Android and iPad works

## 5. Keyboard and pointer

- [ ] **[H6]** Tab reaches every control in a sensible order, with visible focus
- [ ] **[H6]** Enter activates, Escape closes, arrow keys move within lists and menus
- [ ] **[H6]** Focus returns to where it was after a dialog closes
- [ ] Hover feedback, tooltips on icon buttons, right-click menus where expected
- [ ] Text a user may want to copy can be selected

## 6. Forms

- [ ] **[H9]** Submit cannot fire twice and shows progress
- [ ] **[H10]** Input survives rotation, resizing, hiding the app, and a failed submit
- [ ] The right keyboard type, capitalisation, autofill hints, and Next/Done actions
- [ ] Every field has a visible label, not only a hint that disappears
- [ ] Errors sit next to their field and say how to fix it
- [ ] Validation waits until the user has finished the field

## 7. Motion and gestures

- [ ] **[H11]** Reduce motion is respected
- [ ] **[H11]** Every swipe or long-press action is also available as a button or menu item
- [ ] Animations do not delay the next action

## 8. Language

- [ ] **[H12]** No user-facing literal in code; plurals use the localisation tools
- [ ] **[H12]** Dates, numbers, and currency follow the locale
- [ ] Layout holds with text about 40% longer, and in right-to-left

## 9. Performance

- [ ] Scrolling is smooth in a profile build on a slow phone, never judged in debug
- [ ] Long lists are lazy; images are decoded near display size
- [ ] The first useful screen appears quickly on a cold start

## Review reporting format

```
[H3] lib/features/cart/ui/cart_page.dart:42 — the delete IconButton has no
     tooltip or semantic label. TalkBack says "button".
     Fix: tooltip: l10n.removeFromCart

[S2] lib/features/cart/ui/total_row.dart:18 — literal Color(0xFF3B82F6)
     instead of the theme colour. Suggestion, not a defect.
```
