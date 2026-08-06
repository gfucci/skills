# Accessibility and Theming

Bootstrap supplies styles and generic component behavior; the application remains responsible for semantic meaning, accessible names, contrast, and state communication.

## Semantics and accessible names

- Use native landmarks, headings, links, buttons, form controls, lists, and tables before adding ARIA roles to generic elements.
- Keep heading levels aligned with the page outline even when Bootstrap typography utilities change their visual size.
- Give informative images meaningful `alt` text and decorative images an empty `alt`. Hide decorative icons with `aria-hidden="true"`.
- Give every icon-only control an accessible name with visible text, `aria-label`, or `aria-labelledby`.
- Add `.visually-hidden` text when visual position, iconography, or color otherwise carries meaning alone. Use `.visually-hidden-focusable` by itself for skip links and other controls that become visible on focus.

## State and keyboard behavior

- Use `aria-current="page"` for the active navigation destination.
- Keep `aria-expanded` and `aria-controls` synchronized on collapse and disclosure triggers.
- Keep `aria-selected`, `aria-pressed`, and `aria-checked` synchronized only on widgets whose semantics require them.
- Prefer native `disabled` on form controls. When a custom widget uses `aria-disabled="true"`, also suppress its pointer and keyboard action.
- Preserve a visible focus indicator with sufficient contrast. Use Bootstrap's focus-ring helpers or a project token when custom focus treatment is required.
- Return focus to a sensible control after closing overlays or removing focused content. Verify modal, offcanvas, dropdown, and tooltip behavior entirely by keyboard.
- Keep essential instructions in persistent content; tooltips and popovers may supplement that content rather than becoming its only source.
- Respect `prefers-reduced-motion` for custom animation and preserve Bootstrap's reduced-motion behavior when overriding transitions.

## Validation and live updates

Associate help and error messages with their fields using `aria-describedby`. Move focus to, or provide a linked summary for, the first invalid field after a failed submission when the existing application pattern requires it.

Use live regions deliberately:

- `role="status"` or `aria-live="polite"` for non-urgent completion and progress updates.
- `role="alert"` or `aria-live="assertive"` for urgent failures that require immediate attention.

Place a live region in the DOM before updating its content so assistive technology can observe the change.

## Contrast and non-color cues

Verify actual project colors in every supported mode. Target at least `4.5:1` contrast for normal text, `3:1` for large text, and `3:1` for meaningful non-text boundaries and focus indicators. Bootstrap's default palette does not guarantee that every class combination meets these ratios.

Pair semantic color with text, an icon plus accessible text, or another structural cue. Success, warning, danger, active, and disabled states must remain understandable without color.

## Bootstrap 5 color modes

Apply `data-bs-theme="light"` or `data-bs-theme="dark"` at `<html>` for a global mode or on a component for a scoped mode. Prefer adaptive tokens when a surface should follow that mode:

| Purpose | Adaptive choices |
| --- | --- |
| Surfaces | `bg-body`, `bg-body-secondary`, `bg-body-tertiary` |
| Body text | `text-body`, `text-body-secondary`, `text-body-emphasis` |
| Semantic emphasis | `text-{color}-emphasis` |
| Semantic surface | `bg-{color}-subtle` |
| Semantic border | `border-{color}-subtle` |
| Paired foreground/background | `text-bg-{color}` after contrast verification |

Use fixed `bg-light` and `bg-dark` only when the palette is intentionally fixed across modes. In Bootstrap 5, replace deprecated `.text-muted` with `.text-body-secondary` and use `data-bs-theme="dark"` for dark navbar styling instead of `.navbar-dark`.

## Customization ladder

1. Use an existing project token or component variable.
2. Override a Bootstrap component's local CSS variables at the narrowest stable scope.
3. Override Bootstrap Sass variables before Bootstrap imports for global design-system changes.
4. Extend the Bootstrap Utility API for a recurring utility that has a stable semantic need.
5. Add a project component selector for behavior that the preceding layers cannot express clearly.

Keep custom rules in the project's managed stylesheet bundle. Reserve inline styles for truly dynamic values, such as a server-calculated progress width, and expose equivalent state to assistive technology.

