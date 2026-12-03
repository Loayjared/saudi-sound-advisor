---
name: venue-acoustics
description: Analyzes what a room or venue does to sound and decides which audio system families fit it, from text descriptions only. Use after sound-advisor intake, or when someone asks about room acoustics, echo, bass boom, majlis or tent sound, ceiling height for Dolby Atmos, speaker placement, or whether a soundbar can cover a big space. Arabic triggers include صدى، دبدبة، المجلس كبير، هل الساوند بار يكفي، السقف، توزيع السماعات.
---

# Venue Acoustics

Turn the Brief into engineering facts the buyer can act on. Text only: never ask for photos. Keep the output short: 4 to 6 lines plus the system family table.

## 1. Classify the venue

Use `references/venues.md` to map the venue to its acoustic profile and typical failure modes (majlis with U seating, open tent, hall, apartment with neighbors, etc).

## 2. Compute what matters (show numbers, then plain meaning)

* **Area and volume** from dimensions (or the estimate; label it).
* **Room modes** if dimensions known: f = 343 / (2 × d) for length, width and height. Mention the lowest one and when it matters (seat against the back wall boosts the length mode).
* **Coverage need**: the farthest listener distance. Every doubling of distance loses about 6 dB in open air (less indoors). If the farthest seat is over about 5 m or people exceed about 10, single point sources (one soundbar) struggle for dialogue at the far seats.
* **Height channel check**: Dolby recommends a flat reflective ceiling between about 2.3 and 3.7 m for up firing drivers. Outside that, or with fabric, sloped, coffered or open ceilings, up firing has little value. Say so plainly.
* **Reverb read**: hard empty room → harsh and less clear speech, treat before upgrading; soft room → needs more output; tent or outdoor → no reflections, bass falls off, virtual surround and up firing do nothing.

Run `scripts/room_math.py` if Python is available for the numbers; otherwise compute by hand.

## 3. Choose 2 to 3 system families

From `references/system-families.md`, choose the families that can actually work, ranked, with one line why and one line what it costs in convenience. Examples: soundbar with real rears; AV receiver with passive speakers; active PA pair with subwoofer; distributed ceiling or wall speakers; portable party speakers; rent for occasional events.

State the required minimums the market scout must search for (for example: real center channel, wireless or wired rears, sub size, eARC, Wi-Fi casting, mic input, battery).

## 4. Room first fixes

List up to 3 cheap fixes that beat a product upgrade when relevant (rug between screen and seating, curtains, moving the sofa off the back wall, sadu or fabric on bare walls, sub placement crawl). Use local items.

## Output format

```
المكان يقول:
• …(number → meaning)
الأنظمة اللي تنفع:
| النوع | ليش | ضريبته |
المطلوب في البحث: …
قبل لا تشتري: …
```
