# alybee-plugins

My Claude Code plugins, grouped by stack.

- **One shelf (marketplace) per stack**: `ios/`, `web/`, `android/`. Each has its own `.claude-plugin/marketplace.json`.
- **One box (plugin) per framework or role** on each shelf: my own plugins live here; third-party ones are referenced from their repo, not copied.
- **Activation is per project**: a project only gets the boxes it installs.

## Usage

```
/plugin marketplace add ~/Workspace/alybee-plugins/<stack>   # once per shelf
/plugin install <plugin>@alybee-<stack>                       # scope: project
/plugin marketplace update alybee-<stack>                     # after editing a shelf
```

Check `/plugin` → Installed: each plugin shows its skill count.

JSON has no comments: the one-line reminder for each plugin is its `description` (shown in Discover). The reasoning lives here.

## iOS — `alybee-ios`

| Plugin | What | When |
|---|---|---|
| `ios` | My skills: App Store copy & screenshots, SwiftUI accessibility, iPhone Duo / iPad layout | Every iOS app |
| `swiftui-expert` | AvdLee: SwiftUI state, composition, performance, Liquid Glass | On trial |
| `swift-testing-expert` | AvdLee: Swift Testing, XCTest migration | When writing tests |
| `swift-concurrency` | AvdLee: async/await, actors, Sendable, Swift 6 | Concurrency work |

- **Don't combine blindly**: `swiftui-expert` overlaps Apple's `swiftui-specialist` (user-level skill). Two descriptions competing for the same request: Claude may pick the wrong one or load both. Compare on a real task before keeping both.

## Web — `alybee-web`

| Plugin | What | When |
|---|---|---|
| `astro` | My skill: Astro 7 static, zero-JS, accessibility-first sites | Every Astro project |
| `impeccable` | Polish & audit an existing front (`/impeccable polish`, `audit`, `critique`) | Sites with a strong visual identity |
| `hallmark` | Builds pages from 50 themes, or `custom` | New sites without a visual identity |

- **Don't combine**: `impeccable` and `hallmark` cover the same ground. Enable one per project.
- **Pinned**: `impeccable` at `skill-v4.13.2`, the version validated on the Mine showcase site. Bump the `ref` deliberately.
- **hallmark with Astro**: its pages are self-contained HTML/CSS. Say in the prompt that hallmark decides the design and checks, and the code is Astro components per the `astro` skill. Judge on the first page.
- **Third-party plugins in a subfolder**: both live in a subdirectory of their repo (`plugin/`, `skills/`), hence `git-subdir`. Their own `marketplace.json` tells where.
- `nuxt/templates/AGENTS.md` is **not a plugin**: it is a project template to copy at the root of a Nuxt repo. Plugins cannot carry project instructions.

## Android — `alybee-android`

| Plugin | What |
|---|---|
| `ios-to-android` | Google: port features from an iOS codebase |
| `navigation-3` | Google: Jetpack Navigation 3 |
| `camerax` | Google: CameraX |
| `adaptive` | Google: phones, tablets, foldables, desktop, TV, Auto |
| `edge-to-edge` | Google: edge-to-edge in Compose |
| `testing-setup` | Google: testing strategy and setup |
| `compose-kotlin` | Chris Banes: 6 picked Compose and Kotlin skills |

- **À la carte**: Google's and Chris Banes's repos are each one big plugin. Each Google entry points `git-subdir` at a single skill folder. `compose-kotlin` points at Chris Banes's `skills/` folder (22 skills) and its `skills` list keeps only 6: the whole folder is downloaded, only the listed ones load.
