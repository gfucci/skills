# Bootstrap 5 Anti-patterns

Use this diagnostic checklist when reviewing, rewriting, or migrating existing Bootstrap markup. When a pattern matches, apply its replacement and read the linked authoritative reference in full before editing; that reference remains the source of implementation details.

| Pattern to detect | Required replacement | Authority |
| --- | --- | --- |
| A `.col-*` whose immediate parent is not `.row` | Place the column directly inside a `.row` so gutters and alignment work correctly. | [Layout](layout.md) |
| A nested container used only to create an inner grid | Start a new `.row` inside the existing `.col-*`. Keep a nested container only when it establishes an intentional independent layout boundary. | [Layout](layout.md) |
| `<br>` elements or inline margin and padding used for visual spacing | Compose spacing with Bootstrap gutter, gap, margin, or padding utilities. When the design system needs a reusable value outside the default scale, extend `$spacers` or the Utility API in the managed Sass entry point. | [Utilities](utilities.md) |
| Legacy Bootstrap 4 directional classes such as `ml-*` or `mr-*` | Replace physical-direction classes with Bootstrap 5 logical equivalents such as `ms-*` and `me-*`. | [Utilities](utilities.md) |
| A non-submit button inside a form without an explicit type | Add `type="button"`; reserve `type="submit"` for controls that submit the form. | [Components and Forms](components-and-forms.md) |
| An `<a>` used for an action without a valid `href` | Use `<button type="button">` for actions and `<a href="...">` for navigation. | [Components and Forms](components-and-forms.md) |
| A form control without a programmatically associated visible label | Pair `<label class="form-label" for="...">` with the control's matching `id`; keep placeholders as optional hints. | [Components and Forms](components-and-forms.md) |
| A wide or variable-width table that can exceed the viewport without a responsive wrapper | Wrap it in `.table-responsive` or the appropriate breakpoint-specific `.table-responsive-*` variant. | [Components and Forms](components-and-forms.md) |

