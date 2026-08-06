# Components and Forms

Use the markup and behavior documented for the project's installed Bootstrap 5 release. The patterns below capture the invariants that component composition must preserve.

## Actions and controls

Use an anchor with a valid `href` for navigation. Use a button for an action, and declare its form behavior explicitly.

```html
<a class="btn btn-outline-primary" href="/customers">View customers</a>
<button type="button" class="btn btn-outline-secondary">Preview</button>
<button type="submit" class="btn btn-primary">Save</button>
```

Give icon-only controls an accessible name. Mark decorative icons hidden from assistive technology when their adjacent text already supplies the name.

```html
<button type="button" class="btn btn-outline-danger" aria-label="Delete customer">
  <i class="bi bi-trash" aria-hidden="true"></i>
</button>
```

Use `.btn-group` only for related controls and give the group an accessible label with `aria-label` or `aria-labelledby`.

## JavaScript-backed components

- Give every collapse, dropdown, modal, offcanvas, tab, tooltip, and popover target a unique ID.
- Keep each trigger's `data-bs-target`, `href`, `aria-controls`, `aria-expanded`, and `aria-selected` relationships consistent with the target and current state.
- Prefer declarative `data-bs-*` markup for simple triggers. Use the JavaScript API when application state must coordinate the component.
- Pass a DOM element or selector to Bootstrap APIs. When starting from a jQuery collection, unwrap its first DOM element. Use `getOrCreateInstance` when code may run more than once.
- When reactive rendering replaces component DOM, dispose stale instances and initialize the replacement through that framework's lifecycle.

```javascript
const modalElement = document.getElementById('customer-modal');
const customerModal = bootstrap.Modal.getOrCreateInstance(modalElement);

customerModal.show();
```

Keep Bootstrap loaded through the project's existing bundle. Bootstrap 5 plugins have no jQuery dependency; unrelated project frontend or plugins may still use jQuery.

## Navbar and collapse

Match the toggler, collapse ID, and ARIA attributes. Choose the `navbar-expand-*` breakpoint from the width at which the actual navigation content fits.

```html
<nav class="navbar navbar-expand-lg bg-body-tertiary" aria-label="Primary navigation">
  <div class="container-fluid">
    <a class="navbar-brand" href="/">Brand</a>
    <button
      class="navbar-toggler"
      type="button"
      data-bs-toggle="collapse"
      data-bs-target="#primary-navigation"
      aria-controls="primary-navigation"
      aria-expanded="false"
      aria-label="Toggle navigation"
    >
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="primary-navigation">
      <ul class="navbar-nav me-auto mb-2 mb-lg-0">
        <li class="nav-item">
          <a class="nav-link active" aria-current="page" href="/">Home</a>
        </li>
      </ul>
    </div>
  </div>
</nav>
```

## Modal

Connect the dialog to its visible title. Let Bootstrap supply dialog semantics and focus trapping; add `aria-describedby` when a concise description improves context.

```html
<button type="button" class="btn btn-primary" data-bs-toggle="modal" data-bs-target="#customer-modal">
  Add customer
</button>

<div
  class="modal fade"
  id="customer-modal"
  tabindex="-1"
  aria-labelledby="customer-modal-title"
  aria-hidden="true"
>
  <div class="modal-dialog">
    <div class="modal-content">
      <div class="modal-header">
        <h2 class="modal-title fs-5" id="customer-modal-title">Add customer</h2>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
      </div>
      <div class="modal-body">...</div>
    </div>
  </div>
</div>
```

The HTML `autofocus` attribute does not focus controls when a Bootstrap modal opens. When initial focus is necessary, focus the control in the modal's `shown.bs.modal` event and verify the resulting keyboard flow.

## Forms and validation

- Pair every control with a visible `<label>` using matching `for` and `id` values. Treat placeholders as examples or hints, not labels.
- Use `.form-control`, `.form-select`, `.form-check`, and `.form-label` according to the native control.
- Associate help and error text with `aria-describedby`; add `aria-invalid="true"` and `.is-invalid` to invalid controls.
- Give every feedback element a unique ID. Add `.has-validation` to an input group that contains validation feedback.
- Render server-side validation state on the returned form. Bootstrap's custom client-side validation styles and validation tooltips alone are not exposed reliably to assistive technology.

```html
<div class="mb-3">
  <label for="email" class="form-label">Email address</label>
  <input
    type="email"
    class="form-control is-invalid"
    id="email"
    name="email"
    value="invalid-address"
    aria-invalid="true"
    aria-describedby="email-error"
  >
  <div class="invalid-feedback" id="email-error">Enter a valid email address.</div>
</div>
```

Floating labels still require a non-empty `placeholder` because Bootstrap uses `:placeholder-shown`; the visible `<label>` remains the accessible label.

## Tables and feedback

Wrap wide tables in `.table-responsive` or a breakpoint-specific variant such as `.table-responsive-md`. Preserve native table structure, add a useful caption, and give headers the correct `scope`.

```html
<div class="table-responsive">
  <table class="table table-striped align-middle">
    <caption class="visually-hidden">Customers and available actions</caption>
    <thead>
      <tr>
        <th scope="col">Name</th>
        <th scope="col">Email</th>
        <th scope="col">Actions</th>
      </tr>
    </thead>
    <tbody>...</tbody>
  </table>
</div>
```

Use `role="status"` for polite dynamic updates and `role="alert"` for urgent errors that require immediate announcement. Keep visible status text with spinners; animation alone does not communicate progress.
