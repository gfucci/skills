# Utilities

Use this reference for Bootstrap 5 spacing, flex, display, sizing, text, overflow, and responsive utility composition.

## Spacing

Spacing utilities use `{property}{side}-{size}` at every viewport and `{property}{side}-{breakpoint}-{size}` for responsive variants.

### Margin and padding tokens

- Use `m` as the property for margin.
- Use `p` for padding.

### Side tokens

| Token | Affected sides |
| --- | --- |
| omitted | Top, right, bottom, and left |
| `t` | Top |
| `b` | Bottom |
| `s` | Start: left in LTR and right in RTL |
| `e` | End: right in LTR and left in RTL |
| `x` | Start and end |
| `y` | Top and bottom |

Use `s` and `e` for direction-aware spacing.

### Default size tokens

Bootstrap's default `$spacer` is `1rem`. Its default spacing scale compiles to:

| Token | CSS value | Default calculation |
| --- | ---: | --- |
| `0` | `0` | Zero spacing |
| `1` | `0.25rem` | `$spacer * 0.25` |
| `2` | `0.5rem` | `$spacer * 0.5` |
| `3` | `1rem` | `$spacer` |
| `4` | `1.5rem` | `$spacer * 1.5` |
| `5` | `3rem` | `$spacer * 3` |
| `auto` | `auto` | Margin utilities only |

Projects can override `$spacer` or the `$spacers` Sass map, so inspect the project's configuration when compiled values differ from these defaults.

Examples: `mb-3` applies `1rem` bottom margin at every viewport; `px-2` applies `0.5rem` horizontal padding; `py-md-5` applies `3rem` vertical padding from `md` upward; `ms-auto` applies automatic start margin.

Choose the primitive that represents the relationship:

- Use row gutters for space between grid columns.
- Use `gap-*`, `row-gap-*`, or `column-gap-*` between flex or grid children.
- Use padding for space inside a component boundary.
- Use margin for separation outside that boundary or for alignment such as `ms-auto`.

## Responsive composition

Start with the base behavior and override upward:

```html
<div class="d-grid d-md-flex gap-2 justify-content-md-end">
  <button type="button" class="btn btn-outline-secondary">Cancel</button>
  <button type="submit" class="btn btn-primary">Save</button>
</div>
```

Common families include:

- Display: `d-none`, `d-block`, `d-flex`, `d-grid`, with responsive variants such as `d-md-flex`.
- Flex: `flex-column`, `flex-md-row`, `flex-wrap`, `justify-content-*`, `align-items-*`, and `order-*`.
- Sizing: `w-25`, `w-50`, `w-75`, `w-100`, `w-auto`, `mw-100`, and viewport helpers.
- Text: `text-start`, `text-md-end`, `text-wrap`, `text-break`, `text-nowrap`, and `text-truncate`.
- Overflow: `overflow-auto`, `overflow-hidden`, `overflow-visible`, and `overflow-scroll`.

Use responsive display utilities only when hidden content is genuinely optional at that viewport. Preserve essential content and actions at every supported width.
