# Project Guidelines

<!-- TODO: get the usefull info in the current claude.md -->

## Stack
Nuxt 4, TypeScript (strict), Nitro, ESLint, Vitest, Playwright. Package manager: pnpm.

## Commands
- Lint: `pnpm eslint .`
- Typecheck: `pnpm nuxt typecheck`
- Unit tests: `pnpm vitest run`
- E2E: `pnpm playwright test`
- Build: `pnpm nuxt build`

## Architecture
- App code in `app/`, server code in `server/`.
- `shared/` only for code used by both sides; no Vue or Nitro imports there.
- Business logic lives outside components; reusable reactive logic goes in composables.

## Conventions
- `<script setup lang="ts">` only. No `any`.
- Initial data: `useFetch` / `useAsyncData`. User-triggered requests: `$fetch`.
- Secrets stay in server-only `runtimeConfig`, never in `runtimeConfig.public`.

## Definition of done
- Run lint, typecheck and the relevant unit tests.
- Run E2E if a user flow changed; build if config, SSR or server code changed.
- Never claim a check passed without running it. Report any check you skipped.

## Ask before
- Adding a dependency or Nuxt module (justify it).
- Changing an API contract, the data model, auth or the folder structure.
  Propose the approach and trade-offs, then wait for approval.

## Nuxt docs
When unsure about a Nuxt API, read https://nuxt.com/llms.txt,
then open only the pages relevant to the task.