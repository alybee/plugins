---
name: app-store-copy
description: Use this skill for anything that creates, rewrites, shortens, or localises the text shown on an iOS/macOS App Store product page: the long description, promotional text, or "What's New" release notes. It covers writing from scratch, editing or tightening existing store text (e.g. "punch up", "make it shorter", "too long", "boring"), fixing copy that got rejected for metadata reasons, and adapting copy to other languages or storefronts. It keeps the app's own brand voice and stays within Apple's character limits and metadata rules. Trigger even on casual phrasing like "the store page text", "product page copy", "texte de la fiche App Store", or "release notes for the store". Do not use for keyword, title or subtitle research (ASO), Google Play listings, privacy policies, review replies, in-app copy, or launch posts and emails.
---

# App Store copy

The description and promotional text are **conversion copy**, not search metadata: Apple's App Store search indexes
the title, subtitle and keywords field, not the description. So the job here is to make someone who already landed on
the page want the app. Keyword research belongs to ASO; this skill only borrows its vocabulary so the page speaks the
words users search with.

## 1. Gather the source material first

Good store copy is specific, and specifics live in the project. Before writing, look for and read:

- **Product doc** (PRD, README, pitch): persona, the core pain, the v1 feature list, what is out of scope.
- **Brand voice**: themed UI strings (e.g. a string catalog with theme-prefixed keys), onboarding copy, mascot,
  tagline. Reuse the app's own vocabulary so the store page sounds like the app the user will open.
- **ASO doc**, if present: title, subtitle, keywords per locale. Weave the main terms in naturally.
- **Shipped languages** of the app UI, and the **storefronts** being targeted. They often differ.
- **Privacy facts**: accounts, analytics, crash reporting, where data lives. A privacy claim must be exactly true.

If something decisive is missing (target languages, tone, which fields), ask. Otherwise go with what the docs say.

## 2. Read the rules

Read `references/apple-rules.md` before writing: field limits and the content rules that get metadata rejected.
The ones most often broken by enthusiastic copy: promising features that are not shipped, writing "free" when the
app has (or will have) in-app purchases, and privacy claims that overreach.

## 3. Write each language natively

Write each locale as a native copywriter would, not as a translation of the English. Translated jokes die.

- Pick the register the market expects (tu/vous, tú/usted, du/Sie) and keep it consistent with the app's UI.
- Rebuild puns and themed expressions from that language's own idioms. A Wild West theme in French uses French
  western clichés ("hors-la-loi", "shérif"), not literal English.
- Regional storefronts (fr-CA, es-MX, pt-BR…) get light adaptations of vocabulary and register when the difference is
  real. Otherwise reuse the parent locale and say so.
- If the app UI is not localised in a storefront's language, say in one plain line which languages the app supports.
  The page must not imply a UI the user will not get.

## 4. Structure

**Promotional text (≤170 chars)**: one punchy line, editable anytime without a new build. Good for a seasonal or
launch message. It shows above the description.

**Description (≤4000 chars, plain text)**: aim for roughly 1200–2200 characters. Long enough to answer questions,
short enough to be read.

1. **Hook**: the first 2–3 lines (~150 chars) are all most people see before "more". State the pain and the promise
   in the brand voice. Never open with the app name alone or a feature list.
2. **How it works**: 2–3 short sentences, the core loop in plain words.
3. **Features**: 4–7 bullets (use "•" or "–"; Markdown is not rendered), each a benefit first, then the feature.
4. **Trust**: privacy and accessibility in concrete, verifiable terms.
5. **Closing**: a short call to action in the brand voice.

Keep the theme as seasoning, not fog: every themed line must still say clearly what the app does. A reader who skips
the jokes should still understand the product.

**Niche hook, general body.** When marketing targets one persona but the product is generic, the persona earns the
hook and nothing more. Lead with an example they recognise, among two or three others. Then describe the core loop and
the features with the generic word ("an item", "a thing"), and vary the examples. Someone outside the persona should
still see themselves on the page, because a page that reads as "for X only" turns everyone else away.

**What's New (≤4000)**: only if asked. Short, user-facing, themed but concrete.

## 5. Output format

When writing to a file, use this layout so `scripts/check_lengths.py` can verify it. Each field is a fenced `text`
block holding exactly the text to paste into App Store Connect:

````markdown
## EN — English (U.S.)

### Promotional text

```text
...
```

### Description

```text
...
```
````

Locale headings are `## <CODE> — <name>`; field headings are `### Promotional text`, `### Description` or
`### What's New`. Notes for the human (sources, choices, open points) go outside the code blocks.

## 6. Verify

Run:

```bash
python3 <skill-dir>/scripts/check_lengths.py <listing.md> [--banned word1,word2,...]
```

It prints each field's length against its limit, flags HTML/Markdown that would show up raw, and lists banned words
(competitor names, prices…). Fix and rerun until it is clean. Then reread each language once for tone. Character
limits are easy; a joke that doesn't land is the real failure.
