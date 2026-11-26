# APIs and availability

| API | Availability | Use |
|---|---|---|
| `onGeometryChange(for:of:action:)` | iOS 16+ (back-deployed) | measure a size or inset; round to whole points to avoid thrash during live resize |
| `ViewThatFits(in:)` | iOS 16+ | pick a layout that fits; judges children by their *ideal* size |
| `AnyLayout`, `HStackLayout`, `VStackLayout` | iOS 16+ | switch axis without rebuilding the subtree (identity, focus, animation survive) |
| `containerCornerOffset(_:sizeToFit:)` | iOS 26 | move a custom corner control clear of iPadOS window controls |
| `safeAreaBar(edge:)` | iOS 26 | bar content that reserves its space; `safeAreaInset(edge:)` below that target |
| `GeometryProxy.reservedRegions(kind:options:layoutDirectionBehavior:)` → `[ReservedRegion]` | **iOS 27.1 SDK** | `kind: .division` = the fold, `.occlusion` = e.g. camera; `options: .includeInactive` returns the fold even when flat, so layouts don't reflow mid-fold. `ReservedRegion` has `frame`, `margins`, `isActive` |
| `DeviceHinge` (`status`: `.closed` / `.partiallyOpen` / `.fullyOpen`, `angle`), `DeviceHingeContext` | **iOS 27.1 SDK** | pose-dependent behaviour |
| `@Environment(\.toolbarVerticalEdge)` | **iOS 27.1 SDK** | which edge holds the system's vertical bar (`nil` where there is none) |
| `ArrangementView { primary } secondary: { … }` | **iOS 27.1** (runtime, not just SDK) | two views that stack on the folded Duo and sit either side of the fold unfolded, without reading the fold (pattern 15) |
| `.arrangementViewStyle(.split / .overlay)`, `.split.axes(_:)` / `.overlay.axes(_:)` | **iOS 27.1** | `split` (default) gives each view its share; `overlay` layers primary over secondary and separates them across a fold. A split with no allowed axis shows the primary only |
| `splitArrangementLayoutRatio(_:)` / `(minHorizontal:idealHorizontal:maxHorizontal:minVertical:idealVertical:maxVertical:)`, `splitArrangementLayoutSize(minWidth:…maxHeight:)`, `splitArrangementFixedLayoutSize(horizontal:vertical:)` | **iOS 27.1** | size preferences in a split; the fold and the content's minimum size win over them |
| `overlayArrangementEdge(_:)` (`HorizontalEdge?` / `VerticalEdge?`) | **iOS 27.1** | which side each view takes once an overlay separates |
| `@Environment(\.splitArrangementAxis)` (`Axis?`), `@Environment(\.overlayArrangementZIndex)` (`Int`) | **iOS 27.1** | adapt a pane's content to how it is arranged |
| UIKit `reservedRegionsOfKind:` / `reservedRegions(kind:options:)` | iOS 27.1 SDK | UIKit counterpart; no change notification, read from `layoutSubviews` |
| `contentMargins(_:_:for:)` | iOS 17 | readable column in a `List`/`Form` that keeps the whole width scrolling; counts from the **screen edge**, so add each side's safe-area inset (pattern 12) |
| `NavigationSplitView` | iOS 16 | master/detail in regular width only; collapsed inside a pushed screen it renders empty (pattern 16) |
| `navigationSplitViewColumnWidth(_:)` / `(min:ideal:max:)` | iOS 16 | ignored on an iPad Air 11" in portrait with the 27.1 RC: do not rely on it |
| `toolbar(removing: .sidebarToggle)` | iOS 17 | drops the button that hides the sidebar column |
| `@Environment(\.horizontalSizeClass)` | iOS 14 | `.regular` ⇒ two columns; with the vertical class, the only size-class decision this skill makes |
| `UIViewRepresentable` + `didMoveToWindow` → `window?.windowScene` | any | the scene of the view that shows the app, for an overlay window (pattern 17) |

SwiftUI exposes the fold directly from the 27.1 SDK: no `UIViewRepresentable` probe is needed for it.
A representable is still the way to learn which `UIWindowScene` shows a view (pattern 17).

## `ArrangementView` caveats

From Apple's documentation and one published test (Nil Coalescing, iOS 27.1); **not yet verified in
an app that uses this skill**: check it in the Duo simulator before relying on it.

- Layout only: put it *inside* the `NavigationStack` and attach titles and toolbars to it; no
  navigation container inside it, and not inside a `List` or `ScrollView`. A pane that must scroll
  scrolls on its own.
- A split shares space; it does not stack two pages that scroll as one. A screen that scrolls as a
  single page on the phone changes behaviour if it moves to `ArrangementView`.
- `splitArrangementAxis` and `overlayArrangementZIndex` were seen stale unless the pane's content is
  wrapped in a `ZStack` inside the closure.
- `overlayArrangementEdge` behaved reliably only when set on both views.
- In an overlay, a view that does not fill the arrangement sits top-leading: give it a flexible
  frame with an alignment.
- A custom `ArrangementViewStyle` that lays the views out in its own stack loses the fold handling.
- Behaviour on iPad and non-foldable iPhones is not documented in that test.
- It is a 27.1 **runtime** API. With a lower deployment target the `AnyLayout` + `reservedRegions`
  version stays as the fallback, so adopting it adds a code path rather than removing one.
  Recommend it when the target is 27.1 or later, or for a new screen; do not migrate working panes
  just for it.

## Swift 6 isolation and `onGeometryChange`

The value you measure must be `Sendable`. In a module built with `SWIFT_DEFAULT_ACTOR_ISOLATION =
MainActor` (the default for new targets since Xcode 26), a plain `struct` is main-actor isolated and
the compiler refuses it: "main actor-isolated conformance … cannot satisfy conformance requirement
for a 'Sendable' type parameter". Declare measured value types `nonisolated struct Foo: Equatable,
Sendable`; an optional of it works too (`for: FoldGeometry?.self`). Scalars (`CGFloat`) need nothing.

## The SDK-gating trap

`#available(iOS 27.1, *)` is a **runtime** check: it does not let the code compile with an older SDK.
Two Xcodes can ship the same Swift compiler, so `#if compiler(>=…)` cannot tell them apart either;
`#if canImport(SwiftUICore, _version: …)` can, but `_version` is unofficial and moves between builds.

So: build and archive with an Xcode that carries the API, or defer the work and leave the layout on its
tested behaviour. Once the API is used, `#available` inside the measuring code is the only guard left,
and the project no longer builds with an older Xcode. If the fold is never reported, the layout must
fall back to the behaviour it had without it.

After switching Xcode, build from a fresh derived-data folder: precompiled modules keep the old
Xcode's path and fail with "malformed or corrupted precompiled file".

## Inset rules worth repeating

- A `GeometryProxy.size` is already inset; subtracting insets from it counts them twice.
- Inside `.ignoresSafeArea`, proxies report 0: measure outside it.
- `safeAreaPadding(.top)` consumes the inset for the views inside it.
- Never read insets from `UIApplication`, a `UIWindowScene` found by enumeration, or `keyWindow`.
- `contentMargins` count from the screen edge, not from the safe area: add the inset of each side.
- With a navigation bar, the top inset is the bar's height (82 pt measured on the unfolded Duo); the
  side status column adds nothing at the top. Bar-less screens get ~0 (pattern 7).
