---
name: 貪食蛇
description: A thumb-first snake game drawn as a rail line on a midnight-enamel network map.
colors:
  midnight-enamel: "#0b1230"
  enamel-deep: "#070c22"
  enamel-lift: "#142152"
  porcelain: "#f5f5f2"
  porcelain-soft: "#b9c1dc"
  line-scarlet: "#e21d2d"
  scarlet-press: "#b8121f"
  interchange-amber: "#ffc20e"
typography:
  score:
    fontFamily: "Barlow Semi Condensed, Snake HK, PingFang HK, Noto Sans HK, sans-serif"
    fontSize: "48px"
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: "-0.01em"
    fontFeature: "tnum"
  score-compact:
    fontFamily: "Barlow Semi Condensed, Snake HK, PingFang HK, Noto Sans HK, sans-serif"
    fontSize: "42px"
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: "-0.01em"
    fontFeature: "tnum"
  display:
    fontFamily: "Barlow Semi Condensed, Snake HK, PingFang HK, Noto Sans HK, sans-serif"
    fontSize: "32px"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "0.08em"
  stat:
    fontFamily: "Barlow Semi Condensed, Snake HK, PingFang HK, Noto Sans HK, sans-serif"
    fontSize: "28px"
    fontWeight: 700
    fontFeature: "tnum"
  action:
    fontFamily: "Barlow Semi Condensed, Snake HK, PingFang HK, Noto Sans HK, sans-serif"
    fontSize: "24px"
    fontWeight: 700
    letterSpacing: "0.14em"
  title:
    fontFamily: "Barlow Semi Condensed, Snake HK, PingFang HK, Noto Sans HK, sans-serif"
    fontSize: "22px"
    fontWeight: 700
    letterSpacing: "0.06em"
  lead:
    fontFamily: "Barlow Semi Condensed, Snake HK, PingFang HK, Noto Sans HK, sans-serif"
    fontSize: "19px"
    fontWeight: 700
    letterSpacing: "0.04em"
  body:
    fontFamily: "Barlow Semi Condensed, Snake HK, PingFang HK, Noto Sans HK, sans-serif"
    fontSize: "17px"
    fontWeight: 500
    lineHeight: 1.2
  caption:
    fontFamily: "Barlow Semi Condensed, Snake HK, PingFang HK, Noto Sans HK, sans-serif"
    fontSize: "15px"
    fontWeight: 500
  label-en:
    fontFamily: "Barlow Semi Condensed, Snake HK, PingFang HK, Noto Sans HK, sans-serif"
    fontSize: "14px"
    fontWeight: 500
    letterSpacing: "0.22em"
rounded:
  board: "10px"
  control: "12px"
  panel: "14px"
  pill: "999px"
spacing:
  gap: "12px"
  pad: "15px"
  section: "20px"
components:
  button-primary:
    backgroundColor: "{colors.line-scarlet}"
    textColor: "{colors.porcelain}"
    rounded: "{rounded.control}"
    height: "62px"
  button-primary-active:
    backgroundColor: "{colors.scarlet-press}"
  button-icon:
    backgroundColor: "{colors.midnight-enamel}"
    textColor: "{colors.porcelain}"
    rounded: "{rounded.control}"
    size: "62px"
  platform-display:
    textColor: "{colors.porcelain}"
    rounded: "{rounded.panel}"
    padding: "12px 18px"
  panel:
    backgroundColor: "{colors.enamel-deep}"
    textColor: "{colors.porcelain}"
    rounded: "{rounded.panel}"
    padding: "14px 16px"
  badge-record:
    backgroundColor: "{colors.interchange-amber}"
    textColor: "{colors.midnight-enamel}"
    rounded: "{rounded.pill}"
    height: "28px"
---

# Design System: 貪食蛇

## Overview
**Creative North Star: "The Midnight Line Map"**

The whole game is a network map fired in midnight-blue enamel. The snake is not a creature made of blocks: it is one scarlet rail line being laid across the map, turning only at right angles on rounded bends. Every bite opens a station, and the station tick stays where it was eaten until the tail passes. A crash suspends the line: it drains to a grey dashed route from the crash point back to the tail, and a no-entry roundel marks where it stopped.

Chrome behaves like station furniture: outlined porcelain frames, bilingual labels (Chinese over spaced English caps), and platform-display numerals. The board leads and everything else recedes; nothing sits on the board during play.

The dark ground comes from where people play: in a lit MTR carriage and in bed at night. It is not a category default.

**Key Characteristics:**
- One scarlet line, burning brightest, on a quiet enamel field with a faint porcelain dot grid.
- Station ticks across the line where food was eaten; the food itself is a porcelain interchange ring.
- Amber is held back for the interchange that raises the speed and for the new-record badge.
- Bilingual station-sign labelling: 列車停駛 / SERVICE SUSPENDED, 暫停中 / PAUSED, 設定 / SETTINGS.

## Colors
A restrained enamel field carrying one committed line colour, with porcelain for everything a passenger reads.

### Primary
- **Line Scarlet** (#e21d2d): the snake's line, the primary action (開車 / 繼續 / 再開車), the no-entry roundel, the route mark beside the title. Pressed state is **Scarlet Press** (#b8121f).

### Tertiary
- **Interchange Amber** (#ffc20e): only the food that triggers a speed-up, the new-record badge, the score bump flash, and keyboard focus rings.

### Neutral
- **Midnight Enamel** (#0b1230): the ground. The page uses a radial field from **Enamel Lift** (#142152) through Midnight Enamel to **Enamel Deep** (#070c22).
- **Porcelain** (#f5f5f2): text, outlines, station ticks, the train dot, interchange rings.
- **Porcelain Soft** (#b9c1dc): secondary text and English sub-labels. It is tinted from the enamel, never grey.

### Named Rules
**The One Line Rule.** Scarlet belongs to the line and to the single primary action. Never use it for decoration or as a second accent.

**The Held Amber Rule.** Amber means something is about to change (speed, a record). If it appears without a state change, it is wrong.

## Typography
**One stack for everything:** Barlow Semi Condensed (self-hosted woff2, 500 and 700, Latin subset) sets numerals and English signage. Chinese falls through to **Snake HK**: Noto Sans HK (SIL OFL 1.1) cut by `tools/make_cjk_font.py` to the characters the page uses, at static 500 and 700, about 18 KB each, renamed as the licence requires. Platform Hei faces remain only as a last fallback.

### Hierarchy
- **Score** (700, 48px, 42px on short screens, line-height 0.95, tabular): the platform-display station count.
- **Display** (700, 32px, 0.08em): the 貪食蛇 title.
- **Stat** (700, 28px, tabular): result numbers; also the title on short screens.
- **Action** (700, 24px, 0.14em): primary button labels.
- **Title** (700, 22px, 0.06em): panel and state headings (列車停駛, 設定, 暫停中, 請打直手機玩).
- **Lead** (700, 19px): the swipe hint.
- **Body** (500, 17px): toggles, unit labels.
- **Caption** (500, 15px): best score line, secondary hints, stat labels.
- **Label EN** (500, 14px, 0.22em): SNAKE LINE (15px), SERVICE SUSPENDED, PAUSED, SETTINGS.

### Named Rules
**The Every Glyph Rule.** Any new Chinese text means re-running `tools/make_cjk_font.py`, or the missing characters silently fall back to a platform face.

## Layout
A single portrait column, max 480px wide, filling `100dvh` with safe-area padding (15px sides). Top to bottom: the platform display (min 96px), the stage (flex 1, centred square board sized `min(100cqw, 100cqh)`), and the thumb-zone controls. Sections are 20px apart (14px under 700px height). When the D-pad is on, the controls reserve its height (186px, or 156px on short screens) so the board never resizes between states. The board is a 20×20 grid; line width is 0.58 of a cell and the bend radius half a cell.

## Elevation & Depth
Flat. Depth comes from tonal layering only: the radial enamel field, and translucent enamel panels (88–96% Enamel Deep) over the board. There are no box shadows.

## Shapes
Rounded rectangles throughout: 10px board outline, 12px controls, 14px display strip and panels, fully rounded pills (999px) for switches and the record badge. Outlines are 2px Porcelain; dividers are 1px Porcelain at 22% opacity. On the board, every form is a line, tick or circle with round caps.

## Components
- **Platform display:** a 2px Porcelain outlined strip with the route mark (a scarlet line with a rounded bend running into a porcelain interchange ring), the bilingual title, and the score right-aligned with 最高 below.
- **Primary button:** Line Scarlet fill, Porcelain 24px/700 label with 0.14em tracking, a drawn arrow, 62px tall. Active: Scarlet Press and scale 0.98. Disabled: 32% opacity. Focus: 3px amber ring at 3px offset.
- **Icon button:** 62px square, 2px Porcelain outline, drawn 26px SVG icons with a 2.2–2.6 stroke (sound on/off, settings as two lines with station rings, pause). Active: 14% Porcelain wash.
- **D-pad:** four 62px outlined keys in a cross that fire on pointerdown and flash Line Scarlet for 110ms.
- **Panel:** an outlined Enamel Deep sheet over the lower board, with the bilingual heading, an optional amber 新紀錄 badge, and stats split by a 1px divider.
- **Switch:** 56×32 outlined pill; on is a Line Scarlet fill with the knob moved right.
- **Signature: the line.** Drawn on canvas with sub-cell interpolation, rounded bends, station ticks, the porcelain train dot at the leading end, an expanding ring on each bite, and the suspended drain on a crash.

## Do's and Don'ts
### Do:
- **Do** draw every board element as line, tick or ring in Porcelain, Line Scarlet or Interchange Amber on Midnight Enamel.
- **Do** pair each state heading with a spaced English caps sub-label in Porcelain Soft.
- **Do** keep the board clear of chrome during play; overlays sit only on the lower board when not playing.
- **Do** draw icons as SVG strokes that match the 2.2–2.6 stroke family.

### Don't:
- **Don't** use blocks, apples, glow or neon; that is the category default this world refuses.
- **Don't** reproduce any real railway operator's logo, line names or official colour set.
- **Don't** add drop shadows or glass blur; depth is tonal.
- **Don't** introduce a second accent colour beside Line Scarlet and Interchange Amber.
