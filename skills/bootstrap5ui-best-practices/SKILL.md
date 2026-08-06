---
name: bootstrap5ui-best-practices
description: "Bootstrap-first UI: Use when building, reviewing, or rewriting Bootstrap 5 layouts and components, or correcting their responsive, form, theme, and accessibility behavior. Don't use for backend-only changes or frontends implemented entirely with another UI framework."
---

# Bootstrap 5 UI Best Practices

Treat the project-pinned Bootstrap 5 release as the UI design system: reuse its components, grid, utilities, and CSS variables before adding project-specific CSS. The bundled references describe Bootstrap 5 defaults; when the pinned version differs, consult documentation for that exact version before using version-specific classes or JavaScript APIs.

## Required workflow

1. Inspect the installed Bootstrap version, CSS and JavaScript entry points, neighboring templates, and reusable application components before editing. Keep the project's existing rendering technology and conventions. This step is complete when the exact Bootstrap version, asset path, and closest reusable UI pattern are known.
2. Read every matching reference from [Reference routing](#reference-routing) in full before composing markup. This step is complete when each applicable trigger has a loaded reference.
3. Compose Bootstrap-first: prefer an existing application component, then a Bootstrap component or grid primitive, then utilities, then the smallest project-specific style needed. Place reusable custom styles in the established Sass or CSS entry point and base them on project or Bootstrap variables. This step is complete when every new custom selector and inline style has a product-specific reason that Bootstrap cannot express clearly.
4. Verify the rendered result with the project's normal browser and test workflow. Check each changed breakpoint, interaction, validation state, and supported color mode. This step is complete when every applicable item in [Exit gate](#exit-gate) has been exercised.

## Reference routing

- For changes to containers, rows, columns, grid breakpoints, repeating layouts, or gutters, read [`references/layout.md`](references/layout.md) in full.
- For changes to spacing, flex, display, sizing, visibility, overflow, or responsive utility composition, read [`references/utilities.md`](references/utilities.md) in full.
- For changes to Bootstrap components, buttons, navigation, forms, validation feedback, tables, or Bootstrap JavaScript behavior, read [`references/components-and-forms.md`](references/components-and-forms.md) in full.
- For changes involving interactions, icons, focus, keyboard behavior, state conveyed by color, color modes, contrast, or motion, read [`references/accessibility-and-theming.md`](references/accessibility-and-theming.md) in full.
- For reviews, rewrites, or migrations of existing Bootstrap markup, read [`references/anti-patterns.md`](references/anti-patterns.md) in full, then read every authoritative reference named by a detected pattern in full.
- When more than one trigger applies, read every matching reference.

## Baseline rules

- Build mobile-first: write the smallest-viewport behavior as the base and add breakpoint variants only where the layout needs to change.
- Keep grid structure valid: columns are direct children of rows; nested grids start with a new row inside a column; repeating equal-width content uses responsive `row-cols-*` when it is simpler than per-column spans.
- Match elements to behavior: anchors navigate, buttons perform actions, and non-submit buttons inside forms declare `type="button"`.
- Keep one project-managed Bootstrap CSS and JavaScript entry point. Use Bootstrap 5 `data-bs-*` attributes, pass DOM elements to programmatic APIs, and retrieve repeatable instances with `getOrCreateInstance`.
- Use logical direction utilities such as `ms-*` and `me-*`, and use color-mode-aware tokens for surfaces and text that must adapt.
- Preserve semantic HTML, visible focus, accessible names, and non-color cues while composing Bootstrap classes.

## Exit gate

- Render at the narrowest supported width and on both sides of every changed breakpoint; confirm there is no unintended page-level horizontal overflow.
- Exercise every applicable default, hover, focus, active, disabled, loading, empty, invalid, and success state.
- Navigate changed interactions by keyboard and confirm focus order, focus visibility, accessible names, and ARIA relationships remain correct.
- Check every supported color mode and verify that meaning and contrast survive the theme change.
- Run the smallest relevant frontend build, lint, component test, or browser test required by the project.
