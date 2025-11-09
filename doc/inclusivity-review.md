# Inclusivity Heuristic Review

**Project:** Furry Convention Map Tracker  
**Week 4** - Inclusivity and Project Skeleton

**Reviewed tasks:**
- Task A: Search for conventions near a user entered location (REQ-1, REQ-2, REQ-3, REQ-9, REQ-12)
- Task B: View convention details and nearby hotels (REQ-4, REQ-5, REQ-6, REQ-12)

**Photos:**
- ![Task A - Search layout](../prototypes/task-a-1.png)
- ![Task A - Map and markers](../prototypes/task-a-2.png)
- ![Task B - Convention popup](../prototypes/task-b-1.png)


---

## Findings

### 1) Map relies on hover and color to reveal info
- **Heuristic:** Do not rely on color or hover alone. Support keyboard, touch, and screen readers potentially.
- **Affected:** Task A, steps 4 to 8 (map with pawprint markers)
- **Related REQs:** REQ-2, REQ-3, REQ-10
- **Severity:** Medium
- **Proposed fix:** Make markers focusable with Tab. On focus or Enter, open the same popup as hover. Add a legend and visible text label on selection. Provide aria-label like `aria-label="Anthrocon, July 2025, Pittsburgh"` to help be more outstandish.

### 2) Keyboard users cannot reach map markers
- **Heuristic:** Everything must be operable via keyboard.
- **Affected:** Task A, steps 4 to 8
- **Related REQs:** REQ-2, REQ-10
- **Severity:** Critical
- **Proposed fix:** Use button elements or role="button" for markers with tabindex="0". Arrow keys move between markers. Enter or Space opens popup. Escape closes.

### 3) Low contrast on route lines
- **Heuristic:** Sufficient contrast for key visuals to make it less cluttered.
- **Affected:** Task A, step 7 (lines drawn from user location to conventions)
- **Related REQs:** REQ-2, REQ-10
- **Severity:** Medium
- **Proposed fix:** Thicken lines and add a light halo or outline so they remain visible on different map tiles. Use colors that meet against typical map backgrounds, or add a label chip on focus.

### 4) Popup content lacks semantic structure and labels
- **Heuristic:** Screen readers need roles, labels, and logical reading order.
- **Affected:** Task B, steps 1 to 6 (popup with details, hotels, links)
- **Related REQs:** REQ-4, REQ-5, REQ-6, REQ-10, REQ-11
- **Severity:** High
- **Proposed fix:** Use semantic HTML in the popup. Example: h2 for name, list for details, button for "View Nearby Hotels", role="dialog" with aria-labelledby. Ensure focus moves into the dialog and returns to the trigger on close.

### 5) Error and empty states are unclear
- **Heuristic:** Clear language and recovery guidance.
- **Affected:** Task A alternative path (no results) and geocoding failures. (Like Anartica or any other user input that won't match)
- **Related REQs:** REQ-1, REQ-2, REQ-3
- **Severity:** Medium
- **Proposed fix:** Show a clear message like "No conventions near Australia." Include a "Try another city" link and keep keyboard focus on the message region with role="status" or role="alert" as appropriate.

### 6) Motion and reduced motion preference
- **Heuristic:** Respect reduced motion settings.
- **Affected:** Task A step 7 (animated lines), Task B popup transitions
- **Related REQs:** REQ-10
- **Severity:** Low
- **Proposed fix:** Detect `prefers-reduced-motion` and switch off line animations and popup fades for those users.

### 7) Touch target sizing
- **Heuristic:** Adequate touch target size and spacing.
- **Affected:** Task A markers and Task B buttons
- **Related REQs:** REQ-10
- **Severity:** Medium
- **Proposed fix:** Minimum 44x44 px (44x44 seems good to me) targets with spacing so users do not accidentally tap the wrong marker. Add a "Zoom to selected" control.

---

## Top 5 Prioritized Issues

| Priority | Issue | Target Sprint | Acceptance Criteria |
|----------|-------|---------------|---------------------|
| 1 | Keyboard access to all markers and popups (Findings 1 and 2) | Sprint 1 | Tabbing reaches every visible marker. Enter or Space opens its popup. Escape closes it and returns focus to the marker.|
| 2 | Popup semantics and focus management (Finding 4) | Sprint 1 | Popup has role="dialog" and aria-labelledby. On open, focus moves to the popup header. On close, focus returns to the trigger. |
| 3 | Clear empty and error states (Finding 5) | Sprint 1 | When search returns no nearby results, a message region with role="status" is shown, contains a next step, and focus moves to it. |
| 4 | Contrast and visibility of route lines (Finding 3) | Sprint 2 | Route lines remain distinguishable on light and dark map tiles. Visual QA shows at least one of: thicker stroke, outline, or labeled chip on focus. |
| 5 | Reduced motion support (Finding 6) | Sprint 2 | With system setting "Reduce motion" on, animated lines and popup transitions are disabled. Manual QA confirms no animations. |

**Notes:**
- REQ-10 is the main umbrella for desktop UI quality and responsiveness.
- REQ-11 covers basic security, but some ARIA and role usage supports robust behavior too.
- REQ-12 logging: log when reduced motion is applied and when keyboard mode is detected, so we can test these paths.

---

## Planned Fixes and REQ Mapping

- Keyboard and screen reader support: REQ-2, REQ-10
- Clear errors and empty states: REQ-1, REQ-2, REQ-3
- Popup structure and roles: REQ-4, REQ-5, REQ-6, REQ-10
- Contrast and visibility: REQ-2, REQ-10
- Reduced motion: REQ-10
