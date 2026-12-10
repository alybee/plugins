# Content collections (Content Layer API)

Use a collection for long, editorial content kept as Markdown (legal pages,
FAQ entries, articles). Short UI strings belong in typed dictionaries, not here.

## Define

```ts
// src/content.config.ts   (this exact path; .js / .mjs also work)
import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const legal = defineCollection({
  loader: glob({ base: './src/content/legal', pattern: '**/*.md' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    updated: z.coerce.date(),
  }),
});

export const collections = { legal };
```

- `z` comes from `astro/zod` (not from `astro:content` any more).
- The schema validates frontmatter **at build**: a missing field fails the build
  with the file name. Make fields required unless there is a real default.
- `z.coerce.date()` accepts `2026-11-26` in YAML and gives a `Date`.
- After changing the config, `astro sync` (or `astro check`, which runs it)
  regenerates the types.

## Entry ids

`glob()` generates each entry's `id` from its path relative to `base`, without
the extension, in a URL-friendly form: `src/content/legal/fr/privacy.md` →
`fr/privacy`. Keep file and folder names lowercase ASCII with hyphens, so the id
is predictable; do not rely on the id to keep accents or capitals.

Organising by language folder (`fr/`, `en/`, `es/`) makes the language the
first id segment.

## Query and render

```astro
---
import { getCollection, getEntry, render } from 'astro:content';

// One entry
const entry = await getEntry('legal', `${lang}/privacy`);
if (!entry) throw new Error(`Missing legal/${lang}/privacy.md`);
const { Content, headings } = await render(entry);

// All entries of one language, sorted
const faq = (await getCollection('faq', ({ id }) => id.startsWith(`${lang}/`)))
  .sort((a, b) => a.data.order - b.data.order);
---
<h1>{entry.data.title}</h1>
<Content />
```

- `getEntry` may return `undefined`: fail loudly at build instead of rendering an empty page.
- `render(entry)` (imported function) replaces the old `entry.render()` method.
- `headings` lists the Markdown headings (`depth`, `slug`, `text`), handy for a table of contents.
- Rendered Markdown is not scoped by your component's `<style>`: style it with
  `:global()` under a wrapper class (`.prose :global(h2) { … }`).

## Parity between languages

A collection does not know that `fr/privacy` and `en/privacy` are the same page.
Check parity in a test or at build: strip the language prefix from every id and
compare the sets per language.

## Markdown and accessibility

- Start the body at `##`: the page's `h1` comes from `data.title` in the template.
- Links get descriptive text ("our privacy policy"), never "here".
- Language switches inside a text (`<span lang="en">Wanted</span>`) can be written as inline HTML in Markdown.
