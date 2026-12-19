# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

delegated: plain HTML + CSS + JavaScript with a `<canvas>` board, zero dependencies and no build step, shipped as a PWA (web app manifest + service worker). Chosen because the game is small, it keeps maintenance trivial, and the files deploy to Cloudflare Pages as-is. Hosting: private GitHub repo `snake` → Cloudflare Pages auto-deploy on push, at `snake-steve.pages.dev` (fallback prefix if taken).

## Users

The owner and the friends and family they send the link to. They play in spare moments: one hand, phone held upright, on public transport or in a queue, and often in bed at night. Many will "Add to Home Screen" and launch it like an app. Some will open the link on a desktop browser.

## Product Purpose

A classic snake game that feels good on a phone: open the link (or the home-screen icon), play a round in a minute or two, try to beat your own best. Success means the controls feel immediate under a thumb, the board is never obscured, and friends come back to beat their score.

## Positioning

Not an app-store snake clone with ads, lives, or currencies. One link, no install required, no account, works offline once opened, and built thumb-first rather than ported from a keyboard game.

## Operating Context

- Phone, portrait only, one-handed; swipe anywhere on the screen to steer.
- Optional on-screen D-pad (toggle in settings) for players who dislike swiping.
- Desktop: arrow keys (and WASD) work.
- Sessions are short and get interrupted: switching apps or locking the phone must pause the game.
- Screens range from small iPhones to large Android phones; lighting ranges from daylight on a street to a dark bedroom.

## Capabilities and Constraints

- Board: square 20×20 grid scaled to the screen width.
- Rules: hitting a wall ends the round (no wrap-around); hitting yourself ends the round; no 180° reversal; rapid swipes queue so no input is lost; food never spawns on the snake.
- Speed: 6 cells/second at start, +0.5 every 5 foods eaten, capped at 14 cells/second.
- Flow: start screen (title, best score, start) → play (pause button; auto-pause on visibility change) → game over (score, new-record callout, play again).
- Persistence: best score, mute setting and D-pad setting in `localStorage` on the device only. No online leaderboard in v1.
- Sound: generated in code with Web Audio (no audio files), on by default, mute toggle remembered. Vibration on eat and on death where supported (Android; iOS Safari does not support it).
- PWA: installable, full-screen standalone, works offline; updates arrive automatically on next open when online (network-first for the page).
- Page must not scroll, bounce, or zoom while swiping.
- v1 scope is classic play only: no obstacles, special foods, levels, or multiplayer. No analytics.
- Interface language: Traditional Chinese.

## Brand Commitments

Name: 貪食蛇. The app icon follows the chosen visual direction.

## Evidence on Hand

None. No existing art, screenshots, or assets. Do not invent player counts, reviews, or scores.

## Product Principles

1. The board is the hero; everything else steps back.
2. Input feels instant: no lag, no lost swipes, no accidental scrolling.
3. Eating and dying each get a moment of feel (sound, motion, haptics), and nothing else competes with them.
4. Zero friction: no sign-up, no install wall, no ads, works offline.
5. Interruptions are safe: leaving the app never costs a run.

## Accessibility & Inclusion

Text and controls must stay legible and tappable one-handed on small phones in both bright daylight and a dark room. Respect `prefers-reduced-motion` for non-essential effects. Sound is never the only signal.
