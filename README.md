# LandNavigationPE — The "Pro Enough" Guide to Land Navigation

A friendly, practical, zero-gatekeeping guide to finding your way outdoors with a map, a compass and a phone: read terrain from contour lines, take and follow bearings, correct for magnetic declination without guessing, plan a route and its timing, use GPS well without trusting it blindly, and get un-lost calmly. Written for students, young adults and families; no background assumed.

## Files in This Repository

- **[`pro-enough-land-navigation-guide.md`](pro-enough-land-navigation-guide.md)** — Full Markdown source (figures, Mermaid diagrams and exercises).
- **[`pro-enough-land-navigation-guide.html`](pro-enough-land-navigation-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-land-navigation-guide.pdf`](pro-enough-land-navigation-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, the script that regenerates them (including the fictional Larch Creek topographic map and every number quoted from it).

## What's Inside

1. **Part 1: Why Navigate, and How People Get Lost** — Why map and compass still matter alongside phones (and a 90-second history), the chain of small decisions that gets people lost, a minimal navigation kit (including PLBs and phone satellite SOS), and the habit of staying found.
2. **Part 2: Reading the Map** — Map types and where to get free USGS topos, scale and distance, legends and margin notes, contour lines, terrain features (hill, saddle, valley, ridge, spur, draw, cliff), slope and profiles, latitude/longitude formats and datums, and UTM with a little MGRS/USNG.
3. **Part 3: The Compass and Direction** — Baseplate compass anatomy, bearings and back bearings (with the atan2 math), orienting the map, taking and following bearings, magnetic declination from NOAA's World Magnetic Model, correcting for it without getting it backward, and common compass errors.
4. **Part 4: The Navigator's Toolbelt** — Pace counts, dead reckoning and the 1-in-60 rule, terrain association, handrails, catching features, attack points and aiming off, route timing with Naismith's rule, phones and GPS done right, altimeters, fog and night navigation, and natural navigation with honest limits (and the moss myth busted).
5. **Part 5: The Bluebell Lake Day Route** — One running scenario on a fictional topo map: plan at home, compute bearings and declination, navigate a trail leg and two off-trail legs, aim off in fog, catch a wrong-draw mistake, relocate, and debrief.
6. **Part 6: Real-World Navigation, and When It Goes Wrong** — Off-trail travel and Leave No Trace, orienteering as practice, and a calm "I'm lost" relocation procedure (STOP, resection, catching features, when to stay put and call for help).
7. **Appendix A:** The "Pro Enough" Land Navigation Cheat Sheet (printable).
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More (books, official sources, apps, courses and clubs).
10. **Appendix D:** Answers to the Try It Yourself problems.

> **Safety note:** This guide is not a substitute for hands-on practice, a course, or local knowledge. If anyone is hurt or in danger, call 911 (or your local emergency number) first.

## Build

The HTML and PDF are generated from the Markdown with the Pro Enough build kit:

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-land-navigation-guide.md
```

Regenerate the figures with:

```bash
uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
```

Print the scenario's coordinates, bearings, distances and elevations with `--numbers`.

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-land-navigation-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
