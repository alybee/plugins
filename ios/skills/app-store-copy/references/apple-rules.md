# Apple App Store metadata: limits and content rules

Sources: App Store Connect help ("App information", "Platform version information") and App Review Guidelines §2.3
(Accurate Metadata), §5.2 (Intellectual property), §5.1 (Privacy). Check the live pages if a rule seems to have moved.

## Field limits

| Field              | Limit       | Notes                                                              |
| ------------------ | ----------- | ------------------------------------------------------------------ |
| App name           | 30 chars    | ASO field, not this skill's job                                    |
| Subtitle           | 30 chars    | ASO field                                                          |
| Keywords           | 100 bytes   | ASO field, comma-separated                                         |
| Promotional text   | 170 chars   | Editable anytime without review of a new version; not indexed      |
| Description        | 4000 chars  | Plain text only, line breaks kept; changing it needs a new version |
| What's New         | 4000 chars  | Per version                                                        |

The description is not indexed by App Store search. Web search engines do read it.

## Content rules (what gets metadata rejected or erodes trust)

- **Accurate (§2.3.1, §2.3.7)**: describe only what the shipped version does. No "coming soon", no roadmap features,
  no hidden features. A feature behind a paywall must be clear about it.
- **No prices or promotions in metadata**, with no "free" or "-50%" in the text. Price is shown by the store; the
  text goes stale and reviewers flag it.
- **No other platforms**: don't mention Android, Google Play or other stores.
- **No third-party names** you don't own (competitors, brands, celebrities) and no comparisons with them.
- **No unverifiable superlatives**: "best", "#1", "the only app that…", unless provable and sourced.
- **No keyword stuffing** or lists of search terms in the description or promo text.
- **No fake awards or endorsements**: never imply Apple featured or awarded the app unless it did.
- **Apple trademarks** written correctly, never as a verb or plural: iPhone, iPad, iCloud, Apple Watch, Siri,
  VoiceOver, Face ID. Mention only features the app really integrates with.
- **Privacy claims must match the App Privacy label**: if the app sends anonymous analytics or crash reports, say
  "no account" or "your data stays in your iCloud", not "we collect nothing".
- **Age-appropriate**: the text must fit the app's age rating, so themed humour stays free of violence or crude
  language.
- **Plain text**: no HTML, no Markdown (`**`, `#`, `[]()` show up raw). Use "•" or "–" for bullets.
- **Emoji**: allowed, but sparingly. They can render oddly and several in a row read as spam.
- **Language**: each localisation is in its own language. If the app UI isn't available in that language, say so.
