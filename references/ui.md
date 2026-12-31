# Garage → race → results

Use the [layout brief](../briefs/interface.md). One example system uses graphite #171C21, ivory #F6F2E8 and citron #D4FA58 with graphite lettering. Reserve red for warnings with a text or shape cue. Use one licensed humanist sans with tabular digits, regular and bold. Start at 16 logical units for labels, 22 for position, 48 for speed, 64 for countdown. Space on a 4-unit grid with 8 between related items and 20 between groups. Draw 24-unit icons on a 2-unit stroke. Label unfamiliar symbols. Validate actual platform sizes after Canvas scaling. Check 4.5:1 text contrast on the brightest moving frame and support larger text.

| State | Action and feedback | Exit condition |
|---|---|---|
| Garage | Drag to orbit. Swipe selector or use labelled arrows. A 90 ms press and named selection ring confirm intent. | Only the latest loaded car ID may replace the preview. Keep the old car on failure. |
| Customise | Preview paint under the same strip light. Show old and new names, Apply and Cancel. | Commit once on Apply. Back restores the saved version and focus. |
| Ready | Race locks immediately, shows loading and holds selected setup. Crossfade 180 ms after assets arrive. | One active load token. Failure restores Race and announces Retry. |
| Grid | Show 3, 2, 1, GO from the authoritative start tick with optional ticks and haptics. | Enable driving once at GO. Resume from race time after pause. |
| Racing | Display integer speed with unit and gear, position/field, lap or progress and one nearest rival gap. | Freeze timing on valid finish. Debounce duplicate trigger crossings by race ID. |
| Results | Show place and time first, then best delta with sign, scrollable ranked times and highlighted player. Retry and Garage remain stable. | Persist once, reuse setup for Retry or restore garage selection. |

**Transition contract.** One controller owns destination, focus and raycasts. Disable outgoing input immediately, consume stray taps in a modal blocker and enable only the settled destination. Reversal begins at current alpha. Discard completions from older requests. Animate UI with unscaled time, honour pause separately for race logic. On reduced motion, settle the current target immediately, end camera moves and keep status visible. Re-enabling motion must not replay old transitions.

**Touch test.** Use a full-screen overlay root with an inset child. Divide Screen.safeArea min/max by screen width and height for anchors, zero offsets, refresh on bounds or inset change. Keep scenery full bleed. Bind each held action to its pointer ID. Release on cancel, focus loss and disable. Provide left-handed positions and separate steering from menu navigation. Test 16:9, 20:9 and 4:3, both notch sides, two held fingers, scaled text, long names and three-digit speeds. Tap Race ten times, interrupt halfway, toggle motion and background the app. Expect one load, one active screen, no stuck throttle and no hidden blocker.

## Browser prototype

[Prototype](../ui/index.html) covers garage, loading, race and results. `node scripts/test_ui.js` (Playwright) checks
touch targets, ten taps, back during load, focus loss, retry, paint preview, reduced motion and a slow picture at four
phone sizes. The slow-picture check exists because the title once changed while the old car was still showing.
This is browser evidence only, not Unity uGUI or a phone.
