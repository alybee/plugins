# Scripts, environment variables and CSP

## First question: does this need JavaScript?

Before adding a `<script>`, check whether HTML/CSS does it:

| Need | Without JS |
|------|-----------|
| Disclosure, accordion, FAQ | `<details>` / `<summary>` |
| Dark mode | `color-scheme` + `light-dark()` / `prefers-color-scheme` |
| Reduced motion | `@media (prefers-reduced-motion: reduce)` |
| Tabs-like sections | anchors + `:target`, or separate pages |
| Language choice | plain links, no automatic redirect |
| Modal | `<dialog>` still needs a line of JS to open: question the modal first |

## Processed scripts (the default)

```astro
<button type="button" data-track="app_store_click" data-placement="hero">…</button>

<script>
  // Processed by Astro: TypeScript allowed, imports from npm resolved,
  // bundled as a module, included once even if the component is used many times.
  document.addEventListener('click', (event) => {
    const target = (event.target as Element).closest<HTMLElement>('[data-track]');
    if (!target) return;
    // …
  });
</script>
```

- A `<script>` without attributes is **processed**: type-checked, bundled,
  deduplicated, and hashed by `security.csp`.
- Any attribute other than `src` (including `type`, `is:inline`, `define:vars`)
  makes it **unprocessed**: shipped as written, not bundled, and not covered by
  the CSP hashes. Avoid unless there is a written reason.
- Pass data from the frontmatter to a script through `data-*` attributes, not `define:vars`.
- No external `<script src="https://…">`: install the package and import it.
- Scripts are modules, so they run after HTML parsing. No need for `DOMContentLoaded`.

## Production-only code

```astro
<script>
  if (import.meta.env.PROD) {
    const { init } = await import('@aptabase/web');
    // …
  }
</script>
```

`import.meta.env.PROD` / `DEV` are replaced at build time, so the dev-only
branch is removed from the production bundle.

## Environment variables: `astro:env`

```js
// astro.config.mjs
import { defineConfig, envField } from 'astro/config';

export default defineConfig({
  env: {
    schema: {
      PUBLIC_ANALYTICS_HOST: envField.string({ context: 'client', access: 'public' }),
      PUBLIC_ANALYTICS_KEY: envField.string({ context: 'client', access: 'public' }),
    },
  },
});
```

```ts
import { PUBLIC_ANALYTICS_HOST, PUBLIC_ANALYTICS_KEY } from 'astro:env/client';
```

- `context: 'client', access: 'public'` values end up **in the client bundle**:
  never put a secret there. A client secret does not exist.
- Values are inlined at **build** time: changing `.env` requires a rebuild.
- Secrets (`access: 'secret'`) are server-side and only make sense with SSR; a
  static site has none. Deploy credentials belong to deploy scripts, not to Astro.
- `.env` is never committed. Keep a `.env.example` with every key and no value.

## Content Security Policy: `security.csp`

Stable since Astro 6. Enabled in `astro.config.*`:

```js
export default defineConfig({
  security: {
    csp: true, // or an object to add directives and resources
  },
});
```

- Astro computes a hash (SHA-256 by default) of every script and style it
  processes and writes a `<meta http-equiv="content-security-policy">` in each page.
- Allowing an extra origin (an analytics host in `connect-src`, for example) uses
  the object form. **Read the configuration reference for its exact shape
  before editing**: https://docs.astro.build/en/reference/configuration-reference/
- Not applied in `astro dev`. Test with `build` + `preview`.
- External scripts and styles are not hashed for you; `'unsafe-inline'` cancels
  the hashes of its directive. Do not use either.
- Files in `public/` are outside Astro: an HTML file there needs its own `<meta>` CSP.

### Server headers next to it

A `<meta>` CSP cannot carry `frame-ancestors`, `report-uri` or `sandbox`. Set
those as an HTTP header (for example in `.htaccess`), **and nothing else in that
header**. When two policies apply, the browser enforces both: a header with its
own `script-src` would block the scripts the `<meta>` policy allows.

Other headers that belong on the server, not in Astro: `Strict-Transport-Security`,
`X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`, cache control.
