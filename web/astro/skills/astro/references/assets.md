# Images and static files

## `src/assets/` or `public/`?

| Put it in | When | What Astro does |
|-----------|------|-----------------|
| `src/assets/` | Shown on a page (hero, illustrations, screenshots) | Optimises at build: resizes, converts, hashes the name, adds width/height |
| `public/` | Must keep its exact URL or bytes: favicon, `robots.txt`, `.htaccess`, downloadable originals, legacy URLs | Copies verbatim to `dist/`, no processing |

Anything referenced by a fixed URL from outside the site (an app, an email,
App Store Connect) lives in `public/`.

## `<Picture>` and `<Image>`

```astro
---
import { Picture, Image } from 'astro:assets';
import poster from '../assets/wanted-poster.png';
---
<Picture
  src={poster}
  formats={['avif', 'webp']}
  widths={[320, 640, 960]}
  sizes="(min-width: 48rem) 40vw, 90vw"
  alt=""
/>

<Image src={poster} width={160} alt="" />
```

- `<Picture>` outputs `<source type="image/avif">`, `<source type="image/webp">`
  and a fallback `<img>`. Use it for large visuals; `<Image>` for small ones.
- Importing the file (`import poster from …`) lets Astro read its dimensions,
  so `width`/`height` are set and layout does not shift (CLS).
- Sharp is the default image service and comes with Astro (a strict package
  manager may need it installed explicitly).
- The **LCP image** (usually the hero) must not be lazy: pass
  `loading="eager"` and `fetchpriority="high"`. Everything below the fold stays
  lazy (the default).
- Remote images need `image.domains` / `image.remotePatterns` in the config. Prefer local files.

## Alt text: decide, never default

| Image | `alt` |
|-------|-------|
| Decorative (texture, ornament, artwork that repeats nearby text) | `alt=""` — and nothing else, no `title` |
| Carries information (a screenshot showing a feature) | what it shows, in the page's language, in one sentence |
| Contains text that is not elsewhere on the page | that text |
| A link or button whose only content is an image | the destination or action ("Download on the App Store") |
| An official badge (App Store, etc.) | the badge's own words, localised |

- Alt text is translated like any other string: it lives in the dictionaries, never hard-coded in one language.
- Never put text inside an image when it could be HTML. If an artwork has text
  baked in, mark it decorative and write the information as real text next to it.

## SVG

- An SVG icon next to a visible label: `aria-hidden="true"` on the `<svg>`.
- An icon-only control: `aria-label` on the `<button>` / `<a>`, `aria-hidden` on the `<svg>`.
- Inline SVGs can use `currentColor` so they follow the text colour and dark mode.

## Dark mode

An image that does not work on a dark ground gets a dark variant:

```astro
<picture>
  <source srcset={darkSrc} media="(prefers-color-scheme: dark)" />
  <img src={lightSrc} alt="" width={w} height={h} />
</picture>
```

Use `getImage()` from `astro:assets` to get optimised `src` values for this
hand-written `<picture>`.
