# Module: ui

## Goal

State, forms, basic accessibility, responsiveness, consistency, feedback, and copywriting.

## Limits

This module reads code. Visual judgment (alignment, hierarchy, feel) needs screenshots. If the user wants a visual review, suggest a design skill or ask for screenshots. Items that need the real rendered view go under "Not checked".

## Tiers

- **Required:** 1, 2, 3, 4, 5, 8, 9.
- **If the feature exists:** 6 (color tokens exist), 7, 10 (delete actions exist), 11 to 14.
- **Later:** 15, 16.

## Checklist

### Data state

1. **Loading, empty, and error states for every data view.** For every list or detail view that fetches data: something shown while loading, when empty ("No orders yet"), and on failure. Examples: `foreach ($rows as $r)` with no `if (empty($rows))` branch, `data.map(...)` with no `isLoading`/`error` check, `FutureBuilder` with no `hasError`. A main data view missing its empty or error state = 🟡. Report both missing states as one finding.

### Forms

2. **Labels** for every input (`<label for>`, `aria-label`). A placeholder is not a label.
3. **Clear validation messages** next to the wrong field.
4. **Prevent double submit.** Button disabled while submitting, or idempotency on the server.
5. **Correct input types** (`email`, `tel`, `number`, `inputmode`, `autocomplete`).

### Basic accessibility

6. **Contrast** (with color tokens: text and background pairs at least 4.5:1).
7. **Image alt** for meaningful images, `alt=""` for decoration.
8. **Visible keyboard focus** (no `outline: none` without a replacement), clickable elements are `button`/`a`, not `div onclick`.
9. **`lang` attribute** on `<html>`.
10. **Touch targets at least 44px** for mobile buttons.

### Responsive

11. **Viewport meta** present.
12. **No horizontal scroll.** Large fixed px widths, tables with no scroll wrapper.

### Consistency

13. **Color and spacing tokens** used consistently, not random hex/px values across files.

### Action feedback

14. **Success/failure notifications, delete confirmation, undo** for destructive actions.

### Copywriting

15. **Error messages users understand**, not `Error 500` or raw exception text.
16. **Clear CTAs and consistent language** (no mixing "Simpan"/"Save", same tone).

## See also

- Skeletons, optimistic UI, debounce: `performance.md`.
- XSS in templates: `security.md` item 3.
- CSRF in forms: `security.md` item 17.
