# Routing — dynamic routes, translated slugs, endpoints

## File-based routing in one paragraph

Every `.astro`, `.md` or `.ts` file in `src/pages/` is a route. `about.astro`
→ `/about/`. `[id].astro` matches one segment, `[...path].astro` (rest
parameter) matches any number of segments **including none**. In a static
build, a dynamic route must list all its values in `getStaticPaths()`, because
Astro writes one HTML file per value. Static routes win over dynamic ones, and
`404.astro` is the not-found page.

## `getStaticPaths` with typed props

```astro
---
import type { GetStaticPaths, InferGetStaticPropsType } from 'astro';

export const getStaticPaths = (() => {
  return [
    { params: { path: undefined }, props: { page: 'home', lang: 'fr' } }, // → /
    { params: { path: 'en' },      props: { page: 'home', lang: 'en' } }, // → /en/
    { params: { path: 'en/press' }, props: { page: 'press', lang: 'en' } }, // → /en/press/
  ] as const;
}) satisfies GetStaticPaths;

type Props = InferGetStaticPropsType<typeof getStaticPaths>;
const { page, lang } = Astro.props;
---
```

- **The root is `path: undefined`.** Not `''`, not `'/'`. The docs: "Setting the
  rest parameter to `undefined` allows it to match the top level page."
- `params` values are strings (or `undefined` for a rest param), without leading or trailing `/`.
- `props` carry anything else the page needs; they never appear in the URL.
- `satisfies GetStaticPaths` checks the shape without widening the literal types,
  so `InferGetStaticPropsType` gives you `'fr' | 'en'` instead of `string`.
- `getStaticPaths` runs in its own scope: it cannot read variables declared in
  the frontmatter. Import what it needs at the top of the file.

## Translated slugs: one table, one catch-all route

Astro's built-in i18n routing assumes the **same file name** under each locale
folder (`/about/`, `/en/about/`) and offers no translated slugs. For
`/presse/` ↔ `/en/press/` ↔ `/es/prensa/`, own the routing:

```ts
// src/i18n/routes.ts
export const languages = ['fr', 'en', 'es'] as const;
export type Lang = (typeof languages)[number];
export const defaultLang: Lang = 'fr';

export const routes = {
  home:  { fr: '',        en: 'en',       es: 'es' },
  press: { fr: 'presse',  en: 'en/press', es: 'es/prensa' },
} as const satisfies Record<string, Record<Lang, string>>;
export type PageId = keyof typeof routes;

/** Internal links always go through this: leading and trailing slash, never hand-written. */
export function localizedPath(page: PageId, lang: Lang): string {
  const path = routes[page][lang];
  return path === '' ? '/' : `/${path}/`;
}

/** Every language version of a page, for hreflang and the language switcher. */
export function alternates(page: PageId): { lang: Lang; href: string }[] {
  return languages.map((lang) => ({ lang, href: localizedPath(page, lang) }));
}
```

- `satisfies Record<string, Record<Lang, string>>` makes a page missing one
  language a **type error**, while `as const` keeps the exact string literals.
- The catch-all `src/pages/[...path].astro` maps the table to `getStaticPaths()`
  (empty string → `undefined`) and renders the view for `page`, passing `lang`.
- Do **not** use `getRelativeLocaleUrl()` / `Astro.currentLocale` for these
  routes: they know nothing about translated slugs. Pass `lang` as a prop.

## `hreflang` and the language switcher

In the layout `<head>`, one alternate per language plus `x-default`:

```astro
{alternates(page).map(({ lang, href }) => (
  <link rel="alternate" hreflang={lang} href={new URL(href, Astro.site)} />
))}
<link rel="alternate" hreflang="x-default" href={new URL(localizedPath(page, defaultLang), Astro.site)} />
```

`Astro.site` comes from `site` in `astro.config.*`; hreflang URLs must be absolute.

Language switcher: a `<nav aria-label="…">` with plain links, each with
`hreflang` and `lang` (the language name is read in its own language), and
`aria-current="page"` on the current one. No `<select>` + JS.

## Endpoints (sitemap, robots, feeds)

A `.ts` file in `src/pages/` whose name includes the extension is a static
endpoint, written to `dist/` at build:

```ts
// src/pages/sitemap.xml.ts → dist/sitemap.xml
import type { APIRoute } from 'astro';
import { routes, alternates, localizedPath, languages, type PageId } from '../i18n/routes';

export const GET: APIRoute = ({ site }) => {
  const abs = (path: string) => new URL(path, site).href;
  const urls = (Object.keys(routes) as PageId[]).flatMap((page) =>
    languages.map((lang) => {
      const links = alternates(page)
        .map((a) => `<xhtml:link rel="alternate" hreflang="${a.lang}" href="${abs(a.href)}"/>`)
        .join('');
      return `<url><loc>${abs(localizedPath(page, lang))}</loc>${links}</url>`;
    }),
  );
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">${urls.join('')}</urlset>`;
  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
```

## Trailing slashes

With `build.format: 'directory'`, each page is `…/index.html`, and the docs
pair it with `trailingSlash: 'always'`. On a static host, the redirect from
`/faq` to `/faq/` is done by the **server** (Apache `DirectorySlash`), not by
Astro, so always link with the final `/`, through the path helper.
