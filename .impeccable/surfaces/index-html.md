---
version: 1
slug: "index-html"
primary_target: "index.html"
related_targets: []
---

# Surface: 貪食蛇 game screen (index.html)

Scope: the whole app, one screen with start, play, pause, game-over and settings states. Mode: experience (the board leads, chrome recedes).
Audience/job: friends playing one-handed in spare moments, MTR carriage or in bed at night; play a 1–2 minute run, beat own best.
Constraints: see PRODUCT.md (20×20 board, swipe + optional D-pad + keys, speed 6→14 c/s, local best, Web Audio, vibration, PWA, zh-HK copy).
Open decisions: none.

## Direction contract

THESIS: The snake is a rail line being laid across a midnight-enamel network map: it turns only at right angles with rounded bends, every bite opens a station, and dying suspends the line. It refuses the category default of green blocks and a red apple on black.

OWN-WORLD: Midnight-blue enamel ground (#0b1230), porcelain-white station furniture (#f5f5f2), one scarlet line (#e21d2d) burning brightest, amber (#ffc20e) reserved for the interchange that raises speed. Line stroke ≈0.6 cell with round caps and quarter-circle bends; food is a porcelain interchange ring; eaten cells keep a white station tick until the tail passes. Chrome is outlined porcelain with 12px corners, bilingual labels (Hei Chinese over Barlow Semi Condensed caps), tabular numerals like a platform display.

STORY: The player sees a quiet line map, taps 開車, swipes anywhere to steer, watches stations accumulate as the score, and when the line hits a wall or itself the line drains to a dashed grey "suspended" state from the crash back to the tail; a panel shows stations reached and best, and 再開車 restarts in one tap.

FIRST VIEWPORT: Top: a platform-display strip (scarlet line pill, 貪食蛇 / SNAKE LINE, score numerals right, best beneath). Middle: the square board at full width with a faint porcelain dot grid and an idle demo line. Bottom thumb zone: primary scarlet 開車 button full-width, with sound and settings as outlined icon buttons beside it; during play the bottom holds pause and sound (and the D-pad when enabled).

FORM: Fused catalog challenger wayfinding-cartography-signage-midnight-transit-diagram (verdict: wins) chosen by the user over assigned grounded candidate 4 (紅白藍膠袋); seed:76d48071ac443240.

FINISH: "unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance"
