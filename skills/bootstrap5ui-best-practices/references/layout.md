# Layout

Use this reference for Bootstrap 5 containers, grid structure, breakpoints, repeating layouts, and gutters.

## Mobile-first grid

Bootstrap's default grid has 12 columns and uses `min-width` breakpoints. An unqualified class applies from `xs` upward; a qualified class applies at its breakpoint and every larger breakpoint.

| Tier | Infix | Minimum width | Column prefix |
| --- | --- | ---: | --- |
| `xs` | none | `0` | `.col-` |
| `sm` | `sm` | `576px` | `.col-sm-` |
| `md` | `md` | `768px` | `.col-md-` |
| `lg` | `lg` | `992px` | `.col-lg-` |
| `xl` | `xl` | `1200px` | `.col-xl-` |
| `xxl` | `xxl` | `1400px` | `.col-xxl-` |

These are default values and may be changed by the project's Sass configuration.

Use containers according to the page boundary:

- `.container` has responsive maximum widths.
- `.container-fluid` remains full width.
- `.container-{breakpoint}` remains fluid below that breakpoint and gains responsive maximum widths from it upward.

Place top-level rows inside the page's chosen container. Place columns directly inside rows. Start a nested grid with a new `.row` inside an existing column.

```html
<div class="container">
  <div class="row g-3">
    <main class="col-12 col-lg-8">Main content</main>
    <aside class="col-12 col-lg-4">Sidebar</aside>
  </div>
</div>
```

Column spans do not need to total 12, but columns that exceed the available span wrap. Use `.col` for equal flexible columns and `.col-{breakpoint}-auto` for content-sized columns.

## Repeating layouts

Put `row-cols-*` on the row when its immediate columns share the same width. Declare a usable mobile base before larger counts.

```html
<div class="row row-cols-1 row-cols-md-2 row-cols-xl-4 g-3">
  <div class="col"><article class="card h-100">...</article></div>
  <div class="col"><article class="card h-100">...</article></div>
  <div class="col"><article class="card h-100">...</article></div>
  <div class="col"><article class="card h-100">...</article></div>
</div>
```

Use individual `col-*` spans when items need different widths. For example, `col-12 col-md-8` and `col-12 col-md-4` express a main/sidebar relationship that `row-cols-*` cannot.

## Gutters

Use grid gutters for space between columns:

- `g-*` changes both axes.
- `gx-*` changes horizontal gutters.
- `gy-*` changes vertical gutters.
- `g-0` removes gutters.

Large gutters can overflow their container because rows use negative margins. Pair them with appropriate container padding or an intentional `overflow-hidden` wrapper after verifying that clipping is acceptable.
