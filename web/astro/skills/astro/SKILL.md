---
name: astro
description: How to write Astro 7 code for static, zero-JS, accessibility-first sites — components, layouts, dynamic routes with getStaticPaths, translated slugs, content collections (Content Layer API), astro:assets images, astro:env, processed scripts and the built-in CSP. Use whenever you create or edit .astro files, astro.config.*, src/content.config.ts, src/pages/ routes or endpoints, or when an Astro build, check or preview fails. Not for SSR, adapters or UI-framework islands.
---

# Astro 7 — static, zero-JS, accessible

This skill covers **how** to write Astro code. The project's own rules (stack
choices, commands, file layout, golden rules) live in its `AGENTS.md` and
`docs/architecture.md`: read them first, they win over this skill.

## Scope

- **Static output only.** No adapter, no `output: 'server'`, no on-demand
  rendering, no middleware that needs a server, no Actions, no sessions.
- **No UI framework.** No React, Vue, Svelte or Solid integration, so no
  `client:*` directive and no island. Interactivity is HTML/CSS first
  (`<details>`, `:target`, `:has()`, media queries); a processed `<script>` only when
  HTML/CSS cannot do it.
- **TypeScript strict** (`astro/tsconfigs/strictest`). Every component types its props.

## Mental model

An `.astro` file runs **at build time only**. The frontmatter (between the `---`
fences) is TypeScript executed once per generated page. The template becomes
HTML. Nothing reaches the browser except HTML, the component's scoped CSS, and
any `<script>` it contains. Treat it like a function `props → HTML`.

## Component anatomy

```astro
---
interface Props {
  title: string;
  level?: 2 | 3;
  id?: string;
}
const { title, level = 2, id } = Astro.props;
const Heading = `h${level}` as const;
---
<section class="section" aria-labelledby={id}>
  <Heading id={id} class="section__title">{title}</Heading>
  <slot />
</section>

<style>
  /* Scoped by Astro to this component: cannot leak, cannot be overridden by accident. */
  .section { padding-block: var(--space-xl); }
  .section__title { color: var(--color-on-surface); }
</style>
```

- `interface Props` is picked up by `astro check`: a missing or mistyped prop is a type error.
- `<slot />` is the children (`<slot name="x" />` for named slots, filled with `slot="x"`).
- Style with the project's CSS custom properties (tokens). Never hard-code a colour.
- Use `:global(...)` only for content you do not render yourself (Markdown output).
- `class:list={['a', { b: isActive }]}` for conditional classes.

## Rules of thumb

- **Semantic HTML before ARIA.** A `<button>` for actions, an `<a href>` for
  navigation, landmarks (`header`, `nav`, `main`, `footer`), one `h1` per page,
  headings in order. ARIA only when no element expresses it.
- **Every page sets `<html lang>`**, and any passage in another language gets its own `lang`.
- **Images**: `astro:assets` for anything in `src/`, with `alt` always written
  on purpose (`alt=""` for decorative). See `references/assets.md`.
- **Links**: internal links end with `/` when the build uses `build.format: 'directory'`.
- **No `set:html` on untrusted strings.** It bypasses escaping.
- **Data at build time** comes from imports, `getCollection()`, or
  `getStaticPaths()`. No `fetch` to a third-party service during the build
  unless the project's architecture says so.

## Which reference to open

| Task | Open |
|------|------|
| Dynamic route, `getStaticPaths`, translated slugs, language switcher, `hreflang`, endpoint (sitemap, robots) | `references/routing.md` |
| Markdown content, `src/content.config.ts`, schemas, rendering an entry | `references/content.md` |
| Images, icons, `public/` vs `src/assets/`, alt text | `references/assets.md` |
| Any `<script>`, analytics, env variables, CSP, security headers | `references/scripts-csp.md` |

## Outdated or forbidden — and what to use instead

| Don't | Do |
|-------|----|
| `Astro.glob()` | `getCollection()` for content, `import.meta.glob()` for other files |
| `src/content/config.ts`, `type: 'content'`, `entry.slug`, `entry.render()` | `src/content.config.ts` with `loader: glob(...)`, `entry.id`, `render(entry)` from `astro:content` |
| `import { z } from 'astro:content'` | `import { z } from 'astro/zod'` |
| `@astrojs/image` | `astro:assets` (`<Image>`, `<Picture>`) |
| `@astrojs/tailwind`, any CSS framework | the project's native CSS and tokens |
| `client:load` / `client:idle` / `client:visible` | no island; HTML/CSS, or a processed `<script>` |
| `<script is:inline>` or `define:vars` by default | a processed `<script>` (bundled, deduplicated, hashed by the CSP) |
| `<script src="https://cdn…">` | install the package from npm and import it in a processed `<script>` |
| `getRelativeLocaleUrl()` with translated slugs | the project's own path helper (see `references/routing.md`) |
| `@astrojs/sitemap` `i18n` option with translated slugs | a sitemap endpoint built from the route table |
| A full CSP in `.htaccess` / server headers next to `security.csp` | Astro's `<meta>` CSP; headers only for what a `<meta>` cannot carry |
| `import.meta.env.MY_VAR` for typed config | `astro:env` schema + `import { MY_VAR } from 'astro:env/client'` |
| "FID" as a Core Web Vital | INP |

## When this skill does not cover it

Do not write an Astro API from memory. Read the official page first:

- Configuration reference: https://docs.astro.build/en/reference/configuration-reference/
- Routing reference: https://docs.astro.build/en/reference/routing-reference/
- Content collections: https://docs.astro.build/en/guides/content-collections/
- Images: https://docs.astro.build/en/guides/images/
- Environment variables: https://docs.astro.build/en/guides/environment-variables/
- Upgrade guides (breaking changes per major): https://docs.astro.build/en/guides/upgrade-to/v7/

If the docs and this skill disagree, the docs win: say so, and propose a fix to this skill.

## Verify before calling it done

1. `npx astro check` — types in `.astro` and `.ts` files (runs `astro sync` first).
2. `npm run build` — catches `getStaticPaths` mistakes, missing images, schema errors.
3. `npm run preview` — **always** after touching a script, the CSP or headers:
   the CSP is **not applied in `astro dev`**, so dev can hide a blocked script.
4. The project's test suite (axe, links, i18n), when it exists.
