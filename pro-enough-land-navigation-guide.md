# The "Pro Enough" Guide to Land Navigation

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! If you're a student, a new hiker, a parent who keeps ending up as the family trip planner, or someone who just realized that "the blue dot" is the only thing standing between you and a very long afternoon, this guide is for you. You don't need a military background, a shelf of gear, or a head for math. You need a map, a \$20 to \$50 compass, a phone you already own, and a few weekends of practice in a park.

Land navigation sounds like a specialist skill, but it's really three small habits stacked together: **know where you are, know where you're going, and notice early when those two stories stop matching.** A paper map shows you the shape of the land. A compass turns directions into numbers you can follow when you can't see far. A phone or GPS gives you a position at the press of a button, as long as it has battery and sky. Each one fails in its own way. Together, they cover for each other.

You don't have to be a mountain guide or a championship orienteer. You need to be **Pro Enough**: able to plan a route at the kitchen table, read the terrain around you and match it to the map, take and follow a bearing, correct for magnetic declination without guessing which way, keep a rough track of distance, use your phone well without trusting it blindly, and, when things don't add up, stop, think, and get un-lost calmly instead of walking faster in the wrong direction. Everything past that (expedition navigation, precision orienteering, search-and-rescue management) you can grow into later.

The guide is laid out in six parts. **Part 1** covers why navigation still matters, how people actually get lost, and the small kit you need. **Part 2** teaches the map: scale, symbols, contour lines, terrain features, slope, and coordinates (latitude and longitude, UTM, and a little MGRS). **Part 3** is the compass: its parts, bearings, orienting the map, and magnetic declination, done carefully. **Part 4** is the everyday toolbelt: pace counts, dead reckoning, terrain association, handrails and catching features, aiming off, route timing, phones and GPS, altimeters, fog and darkness, and natural navigation with honest limits. **Part 5** is one running, hands-on scenario called **The Bluebell Lake Day Route**: you'll plan an off-trail day hike to a lake on a fictional topographic map, compute the bearings and declination at home, navigate each leg, handle fog, catch and fix a mistake, and get back to the car. **Part 6** covers off-trail travel and Leave No Trace, orienteering as a practice field, and a calm, step-by-step "I'm lost" procedure. The appendices are a printable cheat sheet, a glossary, where to learn more, and answers to the Try It Yourself problems (many of them have right answers you can check).

> [!IMPORTANT]
> **This guide is not a substitute for practice or local knowledge.** Reading about a compass is like reading about swimming. Take the skills to a park, an orienteering meet, or a class (Appendix C lists good ones) before you rely on them somewhere remote. Respect closures, private land, and local rules. If anyone is hurt or in danger, **call 911** (112 in the EU, 999 in the UK) first and navigate second.

*Last updated: December 2026. Magnetic declination changes every year, apps and phone features change every few months, and map products get reissued: check current declination with NOAA's calculator and current app features before each trip.*

---

## Part 1: Why Navigate, and How People Get Lost

### 1. Why Navigation Still Matters (And the 90-Second History Lesson)

#### "Can't I just use my phone?"

Mostly, yes, and you should. A modern phone has a satellite receiver that works with no cell service at all, and good mapping apps will show you on a detailed topographic map in the middle of a wilderness. Phones have made getting lost rarer, and that's great.

But a phone is one device with one battery, and it fails in predictable ways:

- **Battery.** Cold drains lithium-ion batteries fast. A screen at full brightness with GPS tracking on can empty a phone in an afternoon.
- **No map loaded.** Many apps fetch map tiles over the network. Without cell service, you may see a blue dot on a blank gray grid.
- **Damage.** Phones get dropped on rocks, dunked in creeks and sat on.
- **The wrong question.** The blue dot tells you where you are. It doesn't tell you whether the slope between you and the lake is a gentle meadow or a cliff band, unless you can read the map underneath it.

The skills in this guide make your phone *better* (you'll read its map well) and cover you when it quits (you'll carry a paper map and a compass you know how to use). Land managers say the same thing: the U.S. Forest Service warns that GPS devices and phones may fail or lack signal and tells visitors to carry a compass they know how to use and the right maps. The National Park Service puts "map, compass and GPS" together as one of its Ten Essentials.

#### The 90-second origin story

1. **Magnetized needles (about 1,000 years ago):** Chinese writers described magnetized needles that point north and south. Shen Kuo's *Dream Pool Essays* (1088) gives a clear description of one and is often credited with noting that the needle doesn't point exactly at true north. Sailors carried the idea across Asia and Europe over the next few centuries.
2. **Surveyed maps (1700s–1800s):** National surveys started measuring whole countries with triangulation, a chain of carefully measured triangles (yes, trigonometry; *the Pro Enough Guide to Trigonometry* walks through one). The U.S. Geological Survey (USGS) was founded in 1879, and its topographic maps became the backbone of American hiking, forestry and planning.
3. **Contour lines go mainstream (1800s):** Mapmakers had experimented with lines of equal height for a long time, but contour lines only became the standard way to show land shape once survey data was good enough to draw them everywhere.
4. **Orienteering (late 1800s–1900s):** In Scandinavia, map-and-compass navigation grew from military training into a civilian race through the woods. In the early 1930s in Sweden, Gunnar Tillander and the Kjellström brothers developed the liquid-filled compass on a clear baseplate, sold under the name Silva. It's the design you'll use in this guide.
5. **Satellites (1970s–today):** The U.S. built GPS for the military; it became fully operational in the mid-1990s, and the deliberate degradation of civilian accuracy (Selective Availability) was switched off in May 2000. Today phones listen to several satellite systems at once (GPS, Galileo, GLONASS, BeiDou) and usually know where you are to within a few meters outdoors.

```mermaid
flowchart LR
    A["Magnetized needle (China, by 1088)"] --> B["Survey triangulation (1700s-1800s)"]
    B --> C["USGS topo maps (from 1879)"]
    C --> D["Baseplate compass (Sweden, 1930s)"]
    D --> E["GPS fully operational (1990s)"]
    E --> F["Phones with offline topo maps (today)"]
```

The tools changed. The questions didn't: *Where am I? Where am I going? What's between here and there? How will I know if I'm wrong?*

> **Try It Yourself (5 mins):** Without looking at your phone, sketch a map of the route from your home to the nearest grocery store or school. Mark north, two turns, and one landmark you'd recognize from 100 meters away. Now open a map app and compare. Where did your mental map bend the truth? That gap between the map in your head and the real one is exactly what navigation skills shrink.

---

### 2. How People Actually Get Lost

Nobody gets lost all at once. People get lost in small, reasonable-looking steps, each one easy to explain at the time. Knowing the pattern is the best prevention there is, because you'll recognize it while it's happening.

#### The usual chain

Search-and-rescue teams have studied thousands of lost-person incidents; Robert Koester's book *Lost Person Behavior* collects that data by category (hikers, hunters, children, people with dementia and so on), and SAR teams use it to decide where to look. You don't need the statistics to see the common story, though. It usually goes like this:

```mermaid
flowchart TD
    A["Small departure: shortcut, game trail, photo detour"] --> B["Stop checking the map: 'it's just over there'"]
    B --> C["First mismatch: the creek isn't where expected"]
    C --> D["Bend the map to fit: 'that must be the creek'"]
    D --> E["Push on faster to fix it"]
    E --> F["Fatigue, dark, weather"]
    F --> G["Truly lost, often far from the route"]
    C -.->|"Better: STOP here"| H["Stop, think, observe, plan"]
```

The key step is **D: bending the map**. Psychologists call it confirmation bias, and navigators have a nicer name for it: *making the map fit the ground*. You expect to see a creek, you see some kind of drainage, and your brain says "there it is" even though it flows the wrong way. The fix is a habit, covered in §22: **name what you expect to see before you arrive, including which way it should run, and treat a mismatch as information instead of an inconvenience.**

#### Other common causes

- **Leaving the trail at a junction you didn't notice.** Trails fork, and the faint fork often looks like the main one. Many lost hikers simply took the wrong branch.
- **Following a "trail" that isn't one.** Game trails, old logging roads and drainage lines look like paths and then fade out.
- **Splitting the group.** The fast hiker goes ahead, the slow one takes a different fork, and now two people are lost instead of none.
- **Darkness and weather.** Everything is harder in fog, snow or the dark. A late start turns a simple route into a night navigation exercise.
- **Overconfidence in a device.** The phone dies, the app never downloaded the map, or the track was recorded on a different trip.
- **Turning back wrong.** On the way back, everything looks different. A junction you passed easily going out may be invisible coming back.

#### Staying found beats getting un-lost

Experienced navigators don't get lost less because they're better at finding themselves. They get lost less because they **never let their position get very uncertain**. They check the map at every junction, notice each feature they pass ("there's the bridge, right on time"), and keep a rough sense of how far they've come. This is called *thumbing the map*: you literally keep your thumb on your position on the folded map and move it along as you go.

> [!TIP]
> **The 15-minute rule.** Every 15 to 30 minutes, or at every junction, ask yourself: "Can I put my finger on the map within a few hundred meters?" If the answer is no, stop and work it out *now*, while you've only been unsure for a little while.

#### Tell someone

The single best safety step costs nothing: **leave a trip plan with someone who isn't coming.** Where you're going (route and destination), who's going, what car you drove and where it's parked, when you expect to be back, and a "call for help if I'm not back by" time. The Forest Service recommends exactly this. The *Pro Enough Guide to Camping & Backpacking* has a trip-plan template, and the *Pro Enough Guide to Wilderness Survival* covers what to do if you have to stay out overnight.

> **Try It Yourself (10 mins):** Think of the last time you took a wrong turn, on foot or in a car. Write the chain of small decisions that led to it, using the flowchart above as a template. At which step could a single check have stopped it? Then write a three-line trip plan for your next walk and text it to someone.

---

### 3. The Navigator's Kit: Minimum Gear That Works

Navigation gear is cheap, and more of it doesn't make you better. Here's what actually earns a place in the pack, with honest opinions.

| Item | What to get | Rough cost | Notes |
|---|---|---|---|
| **Paper map** | Topographic map of the area, current enough to show trails and roads | Free to \$20 | A free USGS map printed at home works. Waterproof it (a gallon zip bag is fine). |
| **Baseplate compass** | Clear baseplate, rotating bezel marked in 2° steps, liquid-filled housing; adjustable declination is a big plus | \$20 to \$60 | Avoid button compasses and toy compasses; they're for decoration. |
| **Phone** | The one you have, with a topo app and *downloaded* offline maps | You own it | Treat it as a precision tool, not your only tool. |
| **Power** | A small power bank and the right cable | \$20 to \$40 | Keep both warm in cold weather (inside pocket). |
| **Watch or phone clock** | Anything that tells time | | Time is a distance tool (§20, §24). |
| **Pencil and notes** | Pencil, small notebook or a card with your leg plan | A few dollars | Pencils write in the rain; pens often don't. |
| **Whistle** | A loud pealess plastic whistle | Under \$10 | Three blasts is the widely taught signal for help; carries farther than shouting. |
| **Headlamp** | With fresh or charged batteries | \$20 to \$50 | Late finishes are the most common reason a day hike gets hard. |

#### What's worth paying for

- **Adjustable declination** on the compass. It lets you set your local declination once with a tiny screwdriver or key, and then read corrected bearings directly. It removes the single most common arithmetic mistake in navigation (§18). Common examples include the Suunto M-3 D and some Silva Ranger models; check the product page, because model lines change.
- **A sighting mirror** is nice for more precise bearings to distant objects, but optional. A good baseplate compass held correctly gets you within a couple of degrees, which is plenty for most hiking.
- **A clinometer** (an angle scale that measures slope) comes built into some mirror compasses. Useful for avalanche terrain; not essential otherwise.

#### What's marketing

- **Military-style lensatic compasses** are good tools, but they're designed for a different workflow (mils and grid lines, no rotating baseplate edge). For map work, a baseplate compass is easier. Use what you practice with.
- **"Survival" compasses** in knife handles, bracelets and keychains are not navigation tools.
- **Expensive GPS units** are worth it for some people (long battery life, buttons that work with gloves, better in rain), but a phone with offline maps and a power bank covers most day hikers. Section 25 compares them honestly.

#### Satellite messengers and beacons

These don't navigate for you, but they belong in the conversation because they solve the "nobody knows where I am" problem:

- A **personal locator beacon (PLB)** sends a distress signal on 406 MHz through the international search-and-rescue satellite system. In the US it must be **registered with NOAA** (free, online at beaconregistration.noaa.gov), and the registration must be renewed every two years. It's one-way: it says "help, here," nothing else, and has no subscription.
- A **satellite messenger** (two-way text through a commercial satellite network) lets you send and receive messages and trigger an SOS. It needs a subscription.
- **Phones with emergency satellite messaging:** recent iPhones (iPhone 14 and later) and some recent Android phones (for example Google Pixel 9 and later, except the 9a, and some Samsung models depending on carrier) can text emergency services by satellite when there's no cell or Wi-Fi coverage. You need to be outside with a clear view of the sky; trees, canyons and steep slopes can block it, and coverage and terms vary by country and carrier. Check your own phone's settings and try its demo mode at home.

The *Pro Enough Guide to Ham Radio & Emergency Communications* covers all three in more depth.

> [!NOTE]
> **Keep the compass away from magnets.** Strong magnets (phone speakers, magnetic phone cases and mounts, magnetic clasps on bags) can pull the needle off and, in bad cases, permanently **reverse** its polarity so the red end points south. Store the compass away from your phone, and check it against a known direction (or a second compass) before a trip. More in §19.

> **Try It Yourself (15 mins):** Lay out your navigation kit on a table, using the table above as a checklist. Then test it: Does the compass needle settle quickly and point the same way every time you set it down? Is the offline map for your next destination actually downloaded (put the phone in airplane mode and zoom in to check)? Does the headlamp work? Fix whatever fails today, not at the trailhead.

---

### 4. Staying Found: Your First Map Walk

Before we get into contour lines and bearings, let's build the most important habit with the simplest possible tools: a map of a place you know, and your eyes.

#### Set the map to the world

A map is easiest to read when it's **oriented**, meaning turned so that north on the map points to north in the world. Then a road that runs to your left on the map also runs to your left in real life, and you stop doing mental rotations. You don't even need a compass for this in a familiar place: stand at a corner, find the street on the map, and turn the map until the street on paper lines up with the street in front of you. (Section 15 shows how to do it with a compass.)

Navigators keep the map oriented the whole time and turn *themselves* around it. It feels odd for about ten minutes and then becomes natural. Text upside-down on the map is fine. You're reading terrain, not words.

#### Thumb the map

Fold the map so the area you're walking through is showing, put your thumb on your current position, and move it as you go. Every time you pass something on the map (an intersection, a bridge, a building, a stream), tick it off in your head: "Bridge, check. Next is the fork, about 300 meters." That little expectation (*what's next, and about how far?*) is the core of all navigation.

#### Collect features, not just turns

Directions like "left at the second light" are fragile. Navigators remember **features**: a church on the corner, the road dropping downhill to a creek, the power line crossing overhead. Features have shape and size, and you can see them from different angles. On a topographic map, the best features are the land itself: hills, valleys, ridges and streams, which don't get renamed or repainted.

#### Look back

On the way out, turn around at junctions and look at the route behind you. You'll walk it the other way later, and it will look completely different from that direction. This one habit prevents a big share of "turned back wrong" mistakes.

```mermaid
flowchart LR
    A["Orient the map"] --> B["Thumb your position"]
    B --> C["Predict the next feature and distance"]
    C --> D{"Did it show up as predicted?"}
    D -->|"Yes"| B
    D -->|"No"| E["Stop and work it out now"]
```

> **Try It Yourself (30 mins):** Print or open a map of a park or neighborhood you know. Walk a loop of about 2 km with the map oriented the whole time and your thumb on your position. Before each turn, say out loud (or write down) the next feature you expect and roughly how far away it is. Score yourself: how many predictions were right? Do it again on an unfamiliar loop next week.

---
## Part 2: Reading the Map

### 5. Maps: Types, Where to Get Them, and What's on One

A **topographic map** ("topo") shows the shape of the land with contour lines, plus water, vegetation, trails, roads and buildings. A road map or a park brochure map shows you how things connect; a topo shows you what the ground between them is like. For navigation on foot, you want a topo.

#### The main kinds you'll meet

| Map | Typical scale | Good for | Where to get it (US) |
|---|---|---|---|
| **USGS US Topo** (7.5-minute quadrangle) | 1:24,000 | Detailed hiking and off-trail work; the classic US hiking map | Free download (GeoPDF and other formats) from USGS TopoView, The National Map, or the USGS Store's Map Locator; printed copies from the USGS Store |
| **USGS historical topos** | 1:24,000, 1:62,500 and others | Old trails, mines and roads; seeing how an area changed | Free in TopoView (the Historical Topographic Map Collection) |
| **Recreation maps** (commercial waterproof trail maps such as National Geographic Trails Illustrated, and regional publishers) | Often 1:40,000 to 1:75,000 | Trip planning over a larger area; trails and campsites | Outdoor shops, visitor centers, online |
| **Land-agency maps** (Forest Service, National Park Service, Bureau of Land Management, state parks) | Varies | Land ownership, roads, closures, rules | Agency websites and offices |
| **Orienteering maps** | 1:10,000 or 1:15,000 | Very detailed maps of a park or forest made for the sport | Local orienteering clubs |
| **App base maps** (in topo apps on your phone) | Zoomable | Everything, if downloaded for offline use | The app (often a subscription) |

Outside the US, look for the national mapping agency: Ordnance Survey in Great Britain (1:25,000 Explorer and 1:50,000 Landranger maps), Natural Resources Canada's topographic maps, and similar agencies across Europe, Australia and New Zealand.

> [!TIP]
> **Free and good enough.** For a day hike in the US, download the US Topo quadrangle(s) for your area from TopoView as a GeoPDF, print the part you need at 100% scale on letter or legal paper, and put it in a zip bag. Check the trail layer against a current land-agency map, because trails get rerouted and USGS maps don't always keep up. Most USGS maps are in the public domain, so you can print and share them freely (a few US Topo layers, such as Alaska aerial imagery and some 2010–2016 road data, include commercially licensed content noted in the map margin).

#### What's on a USGS-style topo

Traditional USGS topos use a consistent color code, and most other topos borrow it:

| Color | Means | Examples |
|---|---|---|
| **Brown** | Land shape | Contour lines and their elevation labels |
| **Blue** | Water | Streams, lakes, springs, marshes, glaciers |
| **Green** | Vegetation | Woodland, scrub, orchards (white usually means open or no woodland data) |
| **Black** | Human-made features and names | Buildings, trails, railroads, boundaries, labels |
| **Red** | Major roads and survey lines | Highways, land-survey (township and range) lines |

The **margin** (the "collar") is where the important small print lives: the map name and date, the scale and scale bar, the **contour interval**, the coordinate systems and datum, and a **declination diagram** showing the relationship between true north, grid north and magnetic north when the map was made. Read the margin before you read the map. Section 7 goes through the legend and margin in detail.

#### How current is it?

Every map is a snapshot. Roads get built, trails move, forests burn and regrow, beavers rearrange whole valleys. The land shape (contours) changes very slowly, which is one reason terrain is the most reliable thing on the map. Treat trails, roads and especially vegetation boundaries as "probably still about right," and check the date in the margin.

> **Try It Yourself (15 mins):** Open the USGS TopoView website, find the 7.5-minute US Topo quadrangle that covers your home or school, and download the most recent GeoPDF. In the margin, find (1) the map's date, (2) the contour interval, (3) the datum, and (4) the year printed in the declination diagram. Then find the oldest historical map of the same area and spot one thing that changed.

---

### 6. Scale and Distance

#### What scale means

A map's **scale** is the ratio between distance on the map and distance on the ground. At **1:24,000**, one unit on the map equals 24,000 of the same units on the ground: 1 inch on the map is 24,000 inches (2,000 feet) on the ground, and 1 centimeter is 240 meters.

The confusing part is the vocabulary. A **large-scale** map shows a *small* area in *lots* of detail (1:10,000 orienteering map). A **small-scale** map shows a *large* area with *less* detail (1:250,000 regional map). Think of the fraction: 1/10,000 is a bigger number than 1/250,000.

| Scale | 1 cm on the map = | 1 inch on the map = | 1 km on the ground = | 1 mile on the ground = |
|---|---|---|---|---|
| 1:10,000 | 100 m | 833 ft | 10 cm | 6.34 in |
| 1:24,000 | 240 m | 2,000 ft | 4.17 cm | 2.64 in |
| 1:25,000 | 250 m | 2,083 ft | 4 cm | 2.53 in |
| 1:50,000 | 500 m | 4,167 ft | 2 cm | 1.27 in |
| 1:62,500 | 625 m | about 0.99 mile | 1.6 cm | 1.01 in |
| 1:100,000 | 1 km | 1.58 miles | 1 cm | 0.63 in |

The old USGS 15-minute maps at 1:62,500 were popular because one inch on the map is almost exactly one mile.

#### Measuring distance on the map

- **Straight lines:** use the ruler on your compass baseplate, then convert with the scale. Many baseplates include scales for 1:24,000 and 1:25,000 (and sometimes 1:50,000) that read directly in ground distance. Check which scales yours has.
- **Wiggly lines (trails, streams):** lay a piece of string or the edge of a sheet of paper along the route in short straight pieces, marking as you go, then measure the total against the scale bar. Or use the measuring tool in a mapping app.
- **Use the scale bar, not the ratio, on printed copies.** If you print a map at "fit to page," the ratio printed in the margin is no longer true, but the scale bar shrinks along with the map and stays correct. This guide's maps are reproduced at whatever size fits the page; use their scale bars.

#### Map distance vs walking distance

Map distance is horizontal. On a steep slope you walk farther than the map says, but on most hiking slopes the difference is small (a 30% slope adds about 4% to the distance). What matters far more is **effort**: climbing, brush and rough ground slow you down much more than the extra distance does. Section 24 turns distance and climb into time.

#### The UTM grid as a built-in ruler

Most topos print a grid of squares 1 kilometer on a side (the UTM grid, §12). Once you know that, you can estimate distances at a glance: "the lake is about one and a half grid squares north-northwest of the saddle, so roughly 1.5 km." That's often all the precision you need.

> **Try It Yourself (10 mins):** (a) On a 1:24,000 map, two trail junctions are 7.5 cm apart in a straight line. How far apart are they on the ground, in meters and in miles? (b) On a 1:50,000 map, how many centimeters represent 3.5 km? (c) You printed a 1:24,000 map at 80% size. A distance measures 5 cm on your printout. What's the real distance? (Answers in Appendix D.)

---

### 7. The Legend: Symbols, Colors, and the Margin Notes

The legend (key) and margin are the instruction manual for the map. Two minutes with them before a trip saves a lot of confusion later.

#### Symbols worth knowing on US topos

| Symbol (in words) | Meaning |
|---|---|
| Thin black dashed line | Trail or footpath |
| Double line, black or red | Road; red or thicker usually means paved or major |
| Solid blue line | Perennial stream (flows all year) |
| Blue dash-dot or dashed line | Intermittent stream (flows only part of the year) |
| Blue area | Lake or pond; a blue outline with dashes may be intermittent |
| Blue tufts | Marsh or swamp |
| Small black square | Building |
| Brown line with ticks pointing inward | Depression (a closed low spot) |
| Small triangle or "BM" with a number | Survey control point or benchmark with elevation |
| Elevation number with a dot or x | Spot elevation (a summit, a pass) |
| Green tint | Woodland |

Symbols differ between publishers and between map editions, so always check the legend on the map you're actually using. The USGS publishes a free symbol guide for US Topo maps if you want the complete list.

#### The margin notes that matter

- **Map name and adjoining maps.** US Topo maps are named for a feature in them ("Bluebell Lake, MT"). The margin shows the names of the eight neighboring maps, which you need when your route runs off the edge.
- **Date(s).** The publication date and, sometimes, separate dates for different data layers.
- **Scale and scale bar** (§6).
- **Contour interval.** For example, "CONTOUR INTERVAL 40 FEET." The interval varies from map to map with the steepness of the terrain, so never assume it. Some maps add supplementary contours at half the interval, drawn dashed, in flat areas.
- **Elevation units.** US maps are usually in feet; most of the world uses meters. Mixing them up is a classic error.
- **Datum.** The mathematical model of the Earth's shape used to place coordinates on the map, such as NAD83 or the older NAD27. It matters when you combine the map with a GPS (§11).
- **Grid and coordinate notes.** "UTM grid, zone 12," plus tick marks for latitude/longitude at the edges.
- **Declination diagram.** The three norths, and the year the declination applies to. Section 17 explains why that year matters.

> [!CAUTION]
> **Check the contour interval and units every time you pick up a new map.** A slope that looks gentle on a map with a 20-foot interval is twice as steep on a map with a 40-foot interval and the same spacing, and more than three times as steep if the interval is 20 meters (about 66 feet).

> **Try It Yourself (10 mins):** On the map you downloaded in §5, find one example each of a trail, an intermittent stream, a building, a spot elevation, and woodland tint. Then list the names of the adjoining maps on the north and east sides.

---

### 8. Contour Lines: Seeing 3D on Flat Paper

If you learn one map skill well, make it this one. Contour lines turn a flat piece of paper into a 3D model of the land, and once they click, you'll never look at a hillside the same way.

#### The idea

A **contour line** connects points of equal elevation. Imagine the land is slowly flooded: every 40 feet of water rise, you paint a line around the new shoreline. Drain the water, look straight down, and those painted shorelines are the contour lines.

![Top: contour lines of a small hill and a larger, lopsided hill, with a dashed line A to B across both. Bottom: the side profile along A to B, with dotted lines dropping from each contour crossing to its elevation; the gentle west slope has widely spaced lines and the steep east slope has crowded lines](figures/fig02_contours_profile.svg)

*Figure 1. The same terrain from above (contours) and from the side (profile). Every place a contour crosses line A–B becomes a point on the profile.*

#### Rules that never change

1. **Every point on a contour line is at the same elevation.**
2. **Closely spaced lines mean steep ground; widely spaced lines mean gentle ground.** Evenly spaced lines mean an even slope.
3. **Contour lines don't cross or split.** (The rare exception is an overhanging cliff, where lines can appear to touch or merge.)
4. **Every contour line eventually closes on itself**, either on the map or off its edge. A small closed loop is a hilltop (or, with tick marks, a depression).
5. **Index contours** are darker and labeled with their elevation, usually every fifth line. The lighter lines between are **intermediate contours**. On a map with a 40-foot interval, index contours fall every 200 feet.
6. **The Rule of V's: where a contour crosses a stream or valley, it bends into a V or U that points upstream (uphill).** That's how you tell which way water flows, and which way is up, even without labels.

#### Finding the elevation of any point

Find the nearest index contour with a label, then count lines up or down to your point, multiplying by the interval. If your point falls between two lines, estimate: halfway between the 6,400 and 6,440 lines is about 6,420. If you're not sure which way is up, look for a summit spot elevation, a lake (always lower than the slopes around it), or a stream (the Rule of V's).

#### Concave and convex slopes

The spacing *pattern* tells you the shape of a slope, not just its steepness:

- Lines **crowded at the bottom and spread out at the top** mean a **convex** slope: steep at the bottom, rounding off at the top. From the bottom, you can't see the summit; it keeps hiding behind the bulge.
- Lines **spread out at the bottom and crowded at the top** mean a **concave** slope: gentle at the bottom, steepening toward the top, like the inside of a bowl. You can see the whole thing from below.

This matters for route choice (concave slopes get harder as you climb; convex slopes hide what's below you on the way down, including cliffs) and for visibility (can you see your target from here?).

> [!TIP]
> **Make your hand a mountain.** Make a fist and, with a washable marker, draw lines around your knuckles at equal "heights" as if they were contour lines. Then open your hand and look straight down. Valleys between the knuckles become V's pointing up toward your wrist; the knuckles become little hills. It's an old trick because it works.

> **Try It Yourself (15 mins):** On the Larch Creek map in Figure 11 (§29), with a 40-foot contour interval: (a) Which way does Larch Creek flow, east or west? Use the Rule of V's and the index contour labels. (b) What's the elevation difference between the 5,600-foot index contour and the next index contour above it? (c) Find Point 7101. How many index contours do you cross going from the trail junction straight up to it? (Answers in Appendix D.)

---
### 9. Terrain Features: Hill, Valley, Saddle, Ridge, Spur, Draw, Cliff

Contour lines are the alphabet; terrain features are the words. Navigators describe land with a small vocabulary that's worth learning cold, because you'll use it to plan ("follow the spur down to the creek") and to check yourself ("I should be in a saddle, and I'm in one").

![Eight small contour sketches: a hill as closed rings; a saddle as an hourglass between two sets of rings with a red X at the low point; a valley as V-shaped lines pointing upstream along a blue stream; a ridge as long closed ovals; a spur as U-shaped bends pointing downhill; a draw as small V's pointing uphill with a dashed blue line; a cliff as many lines merging along a heavy line with tick marks; a depression as closed rings with inward tick marks](figures/fig03_terrain_features.svg)

*Figure 2. The core terrain features as they appear in contour lines.*

#### The major features

- **Hill (summit, peak, knob):** ground that slopes down in every direction from a high point. Contours form closed rings, the smallest one at the top. A spot elevation often marks the highest point.
- **Saddle (col, pass, notch):** a low point on a ridge between two higher points. Contours form an hourglass shape. Standing in a saddle, the ground rises in two opposite directions and falls in the other two. Saddles are fantastic navigation targets because they're unmistakable and they're often the easiest way across a ridge.
- **Valley:** a long, low area, usually with a stream, between higher ground. Contours form U's or V's that point **upstream**. Broad valleys make U's; tight ones make sharp V's.
- **Ridge:** a long line of high ground, sloping down on both sides, often with summits and saddles along it. Contours form long ovals or long U's pointing away from the main high ground.
- **Depression:** a closed low spot with no outlet, like a sinkhole or a dry pond. Shown by closed contours with tick marks pointing inward (downhill).

#### The minor features

- **Spur:** a short finger of high ground sticking out from the side of a hill or ridge, usually between two draws. Contours form U's or V's pointing **downhill**, away from the high ground.
- **Draw (gully, ravine, couloir):** a small, short valley cut into a slope, often with no permanent stream. Contours form V's pointing **uphill**. Draws and spurs alternate along most hillsides like fingers and the gaps between them.
- **Cliff:** a slope so steep it's vertical or close to it. Contour lines crowd so close they merge, often drawn with a cliff symbol (a heavy line with ticks on the downhill side) or a rock pattern.

Military manuals add **cuts** and **fills** (where a road or railroad was dug through high ground or built up across low ground). You'll see them along old railroad grades, which make excellent handrails (§23).

#### Spur or draw? The test

Spurs and draws look almost the same on the map: both are U's and V's in the contour lines. The difference is the direction the V points relative to the elevation:

- V points **toward higher** contour numbers: it's a **draw** (or valley). Water runs down its middle.
- V points **toward lower** contour numbers: it's a **spur** (or ridge). Water runs off its sides.

If you're on the ground and unsure, look at what a ball would do: on a spur it rolls off to either side; in a draw it rolls down the middle.

> [!TIP]
> **Name the feature, then say where you are on it.** "I'm on the east side of the spur, about halfway down" is far more useful than "I'm on a hill." The more precisely you can describe the ground under your feet, the easier it is to find on the map.

> **Try It Yourself (20 mins):** On the Larch Creek map (Figure 11, §29), identify: (a) the saddle between Elk Knob and Point 7101; (b) the draw that runs from below the saddle down to the trail junction; (c) a second draw on the same slope that runs southwest instead; (d) the feature at Bluebell Lake (what kind of terrain holds a lake?). Then walk outside and find one real spur and one real draw, even if they're tiny ones in a park.

---

### 10. Slope, Profiles, and Reading Steepness

How steep is that hill? It's a planning question (will it slow us down? is it safe?), and the map can answer it with a little arithmetic.

#### Slope as a number

**Slope** is rise over run: how much you climb for the horizontal distance you cover. As a percentage, it's

$$
\text{slope (\%)} = \frac{\text{rise}}{\text{run}} \times 100
$$

and as an angle, it's $\theta = \arctan(\text{rise}/\text{run})$. Use the same units for rise and run.

![A right triangle with a run of 400 feet along the bottom and a rise of 100 feet on the right side; the slope is 100 over 400, or 25 percent, about 14 degrees](figures/fig11_slope.svg)

*Figure 3. Rise comes from counting contours; run comes from measuring the map.*

From the map: count the contour lines between two points and multiply by the interval to get the rise; measure the distance between the points to get the run.

**Worked example.** On a 1:24,000 map with a 40-foot interval, you count 5 contour intervals (rise = 200 ft) between two points 2 cm apart. The run is $2 \times 240 = 480$ m, which is about 1,575 ft. The slope is $200 / 1575 \approx 0.127$, or about 13%, and the angle is $\arctan(0.127) \approx 7^\circ$. A steady uphill trail, nothing scary.

#### Rules of thumb

| Slope (%) | Angle (approx.) | What it's like on foot |
|---|---|---|
| 5–10% | 3–6° | Gentle; barely slows a walker |
| 10–20% | 6–11° | A steady climb; trails often switchback beyond this |
| 20–40% | 11–22° | Steep; hands-on-knees uphill, careful downhill |
| 40–70% | 22–35° | Very steep; slow, tiring, slips are serious |
| 70%+ | 35°+ | Scrambling or climbing terrain; avalanche terrain in snow |

Percentages run past 100%: a 45° slope is 100% (rise equals run). Don't mix up percent and degrees; a "30% slope" is only about 17°.

> [!WARNING]
> **Snow changes everything.** Most avalanches start on slopes between about 30° and 45°, and slopes like that are common on ordinary summer hiking routes. Map slope-angle shading in apps can help you spot them, but navigating avalanche terrain safely takes a dedicated avalanche course and a current local avalanche forecast. This guide doesn't cover it.

#### Drawing a profile

A **profile** is a side view of the land along a line, like the bottom half of Figure 1. To draw one: lay the edge of a sheet of paper along your route on the map, tick the paper wherever a contour crosses it and note the elevation, then move the paper to graph paper and plot each tick at its height. Most mapping apps draw profiles for you automatically when you draw a route. Profiles answer questions like "how much climbing is on this route?" and "can I see the lake from the saddle, or is there a bump in the way?" (That second one is called **intervisibility**: if the straight line between two points passes below the ground on the profile, you can't see one from the other.)

> **Try It Yourself (15 mins):** (a) On a 1:24,000 map with a 40-foot interval, adjacent contour lines are 1 mm apart. What's the slope in percent and degrees? (b) A route climbs from 5,480 ft to 6,470 ft over 2.07 km of horizontal distance. What's the average slope in percent? (c) Use the profile tool in any mapping app (or draw one by hand) for a hill near you, and find its steepest section. (Answers in Appendix D.)

---

### 11. Coordinates I: Latitude and Longitude

Coordinates let you give a position as numbers: to a friend, to a search-and-rescue team, or to your own GPS. You'll meet two main systems. Latitude and longitude work everywhere on Earth and are what phones show by default. UTM (next section) is easier to use with a paper map.

#### The grid on a globe

- **Latitude** measures north or south of the equator, from 0° at the equator to 90° at the poles. Lines of latitude (parallels) run east–west.
- **Longitude** measures east or west of the prime meridian (through Greenwich, England), from 0° to 180°. Lines of longitude (meridians) run north–south and meet at the poles.

One degree of latitude is about 111 km (69 miles) anywhere on Earth. A degree of longitude is 111 km at the equator but shrinks toward the poles (multiply by the cosine of the latitude); at 45° N it's about 79 km. *The Pro Enough Guide to Trigonometry* has the full story of navigation on a sphere.

| Unit of latitude | Ground distance (approx.) |
|---|---|
| 1 degree | 111 km (69 miles) |
| 1 minute (1/60 degree) | 1.85 km (one nautical mile) |
| 1 second (1/60 minute) | 31 m (101 ft) |
| 0.0001 degree | 11 m |

#### Three ways to write the same position

| Format | Example | Notes |
|---|---|---|
| **Decimal degrees (DD)** | 45.90777, −111.00967 | Phones and websites. South latitudes and west longitudes are negative. |
| **Degrees, minutes, seconds (DMS)** | 45°54′27.96″ N, 111°00′34.81″ W | Traditional; on map edges and in older documents. |
| **Degrees and decimal minutes (DDM)** | 45°54.466′ N, 111°00.580′ W | Common in aviation, marine use and many GPS units. |

All three describe the saddle on this guide's Larch Creek map. (The map is fictional; its coordinates are realistic in form, but if you type them into a map app you'll land in real country that looks nothing like Figure 11.)

**Converting DD to DMS:** keep the whole degrees, multiply the decimal part by 60 to get minutes, keep the whole minutes, and multiply what's left by 60 again for seconds. For 45.90777: 0.90777 × 60 = 54.466′, so 54′; then 0.466 × 60 = 27.96″.

> [!CAUTION]
> **Mixed-up formats cause real search delays.** "45 54.466" (DDM) and "45 54 46.6" (DMS) are about 600 meters apart. When you read coordinates to anyone, say the format, include N/S and E/W, and read them twice. Better still, have your phone show them in the format the listener's system uses.

#### Datums: why the same numbers can mean different spots

A **datum** is the model of the Earth's shape that coordinates are measured against. GPS uses **WGS 84**; current US maps use **NAD83**, which for hiking purposes is within a meter or two of WGS 84 in most of the US. Older USGS maps use **NAD27**, and the shift between NAD27 and NAD83 is real: the USGS puts it at roughly 10 to 100 meters for latitude and longitude in the lower 48 states, and around 200 meters for UTM coordinates. If you're plotting GPS positions on an older paper map, set the GPS or app to the map's datum (it's printed in the margin).

> **Try It Yourself (10 mins):** (a) Convert 44.27063° N to DMS and to DDM. (b) Convert 121°45′36″ W to decimal degrees (remember the sign). (c) Open your phone's compass or map app, find where it shows your coordinates, and figure out which format it uses and how to change it. (Answers in Appendix D.)

---

### 12. Coordinates II: UTM and a Little MGRS

Latitude and longitude are awkward on a paper map: degrees aren't the same size in both directions, and measuring "0.003 degrees" with a ruler is nobody's idea of fun. **UTM (Universal Transverse Mercator)** solves this with a square grid in meters. It's the 1-km grid printed on US Topo maps, and it's the friendliest system for map-and-compass work.

#### How UTM works

- The world (from 80° S to 84° N) is divided into **60 zones**, each 6° of longitude wide, numbered 1 to 60 eastward starting at 180°. The lower 48 US states fall in zones 10 (West Coast) through 19 (Maine).
- Inside each zone, positions are given in **meters** as an **easting** (how far east) and a **northing** (how far north).
- Each zone's central meridian is given an easting of **500,000 m**, so eastings are always positive: less than 500,000 west of the center, more than 500,000 east of it.
- In the northern hemisphere, the northing is the distance from the equator in meters. (In the southern hemisphere, 10,000,000 m is added so the numbers stay positive.)
- A **latitude band letter** (C to X, each about 8° tall) is often added to the zone number, as in **12T**.

The Larch Creek saddle is at **zone 12T, 499250 m E, 5083800 m N**: 750 meters west of zone 12's central meridian, and 5,083.8 km north of the equator.

#### Reading a grid reference: right, then up

On the map, the 1-km grid lines are labeled with shortened numbers. A line labeled **499** (often printed in full at the map corners as 499000mE, with the "99" in larger type) is easting 499,000 m. A line labeled **5083** is northing 5,083,000 m.

To read a point's coordinates, always go **right first, then up** ("read right, then up," or "in the house, then up the stairs"):

1. Find the grid line to the **left** of the point: that's the kilometer part of the easting (499).
2. Measure how far right of that line the point sits, in meters (250 m). Easting: 499,250.
3. Find the grid line **below** the point: the kilometer part of the northing (5083).
4. Measure how far above it the point sits (800 m). Northing: 5,083,800.

A **romer** (a small scale printed on many compasses, matched to the map's scale) makes step 2 and 4 quick and accurate. Without one, a ruler and the scale work fine: at 1:24,000, 100 m is about 4.2 mm.

People often shorten grid references by dropping the leading digits, since everyone on a small map knows them. "**992 838**" (a six-figure reference, good to 100 m) or "**9925 8380**" (eight figures, good to 10 m) both mean the saddle, if everyone knows which map you're on.

#### MGRS and USNG in one paragraph

The **Military Grid Reference System (MGRS)** and the **US National Grid (USNG)**, which is used by many US emergency managers and search teams, are UTM with a shorthand. They add two letters that name a 100-km square inside the zone and then give the easting and northing within that square. The saddle is **12T VR 99250 83800** in MGRS/USNG form: zone 12T, 100-km square VR, then 99250 (easting within the square) and 83800 (northing within the square). Drop digits from the end of *each* half to lower the precision: **12T VR 992 838** is good to 100 m. The Larch Creek trailhead, just east of the 500,000 m line, is in a different 100-km square (**12T WR 02450 81080**); 100-km squares change at round-hundred-kilometer lines, so nearby points can have different letters.

> [!TIP]
> **Ask what grid they use.** If you ever report your position to a search team, your phone can usually show latitude/longitude; many SAR teams also use UTM or USNG. Read whatever your device shows, state the format, and they'll convert. Precision matters less than clarity.

> **Try It Yourself (20 mins):** Using Figure 11 (§29), with the grid lines at every 1,000 m: (a) Give the full UTM coordinates of the trail junction (Jct) to the nearest 100 m. (b) Give a six-figure reference for Point 7101. (c) What feature is at 12T 498150 5083680? (d) How far apart, in meters, are the saddle (499250, 5083800) and the lake outlet (499240, 5084580)? (Answers in Appendix D.)

---
## Part 3: The Compass and Direction

### 13. Anatomy of a Baseplate Compass

A baseplate compass is a magnetized needle floating in liquid, mounted in a rotating dial on a clear plastic ruler. That's it. Every clever thing it does comes from how those three parts work together: the **needle** knows where magnetic north is, the **dial** (bezel) stores a direction as a number, and the **baseplate** points the way and lays lines on the map.

![A labeled baseplate compass: red direction-of-travel arrow at the top, index line where the bezel meets the arrow, rotating bezel marked in degrees with N, E, S, W, orienting arrow and orienting lines inside the housing, red-and-white magnetic needle, declination scale, ruler along the edge, romer scale, magnifier, lanyard hole and the clear baseplate](figures/fig01_compass_anatomy.svg)

*Figure 4. The parts of a baseplate compass. Here the bezel is set to about 040°, and the needle sits inside the orienting arrow ("red in the shed"), so the direction-of-travel arrow points along a magnetic bearing of 040°.*

| Part | What it does |
|---|---|
| **1. Direction-of-travel arrow** | Points where you're going (or at what you're measuring). Always away from you. |
| **2. Index line** | Where you read the bearing off the bezel. |
| **3. Rotating bezel (housing)** | The dial, marked 0 to 360°, usually in 2° steps. Turning it "stores" a bearing. |
| **4. Orienting arrow** | The outlined arrow printed in the floor of the housing. It turns with the bezel and always points to the bezel's N. |
| **5. Orienting lines** | Parallel lines in the housing floor, also turning with the bezel. You line them up with north–south lines on the map. |
| **6. Magnetic needle** | Red (or glowing) end points to magnetic north. Damped by liquid so it settles quickly. |
| **7. Declination scale** | Small marks inside the housing, or an adjustable orienting arrow, for dealing with declination (§18). |
| **8. Ruler and map scales** | Measure distances directly on the map. |
| **9. Romer scale** | A tiny grid for reading grid references precisely (§12). |
| **10. Magnifier** | Reading fine map detail. |
| **11. Lanyard** | Keeps the compass attached to you. Use it. |
| **12. Clear baseplate** | Lets you see the map underneath; its long edges are parallel to the direction-of-travel arrow. |

#### The one sentence that explains everything

When the **red end of the needle sits inside the orienting arrow**, the direction-of-travel arrow points along the bearing set at the index line. Generations of instructors have taught this as *"put red in the shed"* or *"put Red Fred in the shed."* Every compass technique in this guide is a variation on that sentence.

#### Holding it right

- Hold the compass **level**, at about waist height, so the needle swings freely.
- Hold it **square in front of your body** with the direction-of-travel arrow pointing straight ahead, elbows tucked in. When you want to turn, **turn your whole body**, not just your hands.
- Keep it away from metal and magnets (§19): belt buckles, trekking poles, cars, phones, and wire fences can all pull the needle.

> **Try It Yourself (10 mins):** Find every part in the table on your own compass. Then stand in an open area, set the bezel to 0°, hold the compass level in front of you, and turn your body until red is in the shed. You're now facing magnetic north. Repeat for 90°, 180° and 270°, and note a landmark in each direction.

---

### 14. Directions as Numbers: Bearings

A **bearing** (also called an **azimuth**) is a direction measured as an angle **clockwise from north**, from 0° to 360°. North is 0° (or 360°), east is 90°, south is 180°, west is 270°. Numbers beat words like "north-northwest" because you can follow them precisely, write them down, and do arithmetic with them.

| Direction | Bearing | Direction | Bearing |
|---|---|---|---|
| N | 0° | S | 180° |
| NNE | 22.5° | SSW | 202.5° |
| NE | 45° | SW | 225° |
| ENE | 67.5° | WSW | 247.5° |
| E | 90° | W | 270° |
| ESE | 112.5° | WNW | 292.5° |
| SE | 135° | NW | 315° |
| SSE | 157.5° | NNW | 337.5° |

#### Which north?

A bearing only means something if you know which north it's measured from: **true north** (the geographic North Pole, the direction of map meridians), **grid north** (the vertical lines of the UTM grid, within a degree or two of true north on most US maps), or **magnetic north** (where your compass needle points). Sections 17 and 18 deal with the difference. Until then, just remember that a bearing should always come with a label: "340° grid," "329° magnetic."

#### Back bearings

The **back bearing** is the direction straight back the way you came: add 180° if the bearing is less than 180°, subtract 180° if it's 180° or more. If you walk out on 060°, you walk home on 240°. Back bearings are also how you fix your position from known landmarks (§38).

#### Bearings and coordinates: a little trig

If you know two positions in UTM, you can compute the grid bearing and distance between them with the same math your phone uses. With $\Delta E$ and $\Delta N$ the differences in easting and northing (destination minus start):

$$
d = \sqrt{\Delta E^2 + \Delta N^2}, \qquad \theta = \operatorname{atan2}(\Delta E,\ \Delta N)
$$

(add 360° if θ comes out negative). Note the order: bearings are measured from north, clockwise, so the easting goes *first* in atan2, the opposite of the math-class convention. Going the other way, if you walk distance $d$ on bearing θ, your position changes by $\Delta E = d \sin\theta$ and $\Delta N = d\cos\theta$.

**Worked example (Larch Creek).** From the trail junction (499800, 5081810) to the saddle (499250, 5083800): $\Delta E = -550$, $\Delta N = 1990$. Distance $= \sqrt{550^2 + 1990^2} \approx 2065$ m. Bearing $= \operatorname{atan2}(-550, 1990) \approx -15.4^\circ$, so $360 - 15.4 = 344.6^\circ$ grid. You'll use this number in Part 5. *The Pro Enough Guide to Trigonometry* explains atan2 and why it's the right tool.

```python
import math
dE, dN = 499250 - 499800, 5083800 - 5081810
print(round(math.hypot(dE, dN)), round(math.degrees(math.atan2(dE, dN)) % 360, 1))
# 2065 344.6
```

You'll rarely do this in the field (the protractor built into your compass does it in five seconds), but it's handy for checking plans at home and it's what route-planning software does under the hood.

> [!NOTE]
> **Mils.** Military compasses often use **mils** instead of degrees: the US military circle is 6,400 mils, so 1° is about 17.8 mils. If you borrow a lensatic compass, check which scale you're reading.

> **Try It Yourself (10 mins):** (a) What are the back bearings of 035°, 180°, 271° and 359°? (b) You walk 400 m on a bearing of 120°. How far east and how far south have you moved? (c) Compute the grid bearing and distance from the Larch Creek saddle (499250, 5083800) to Elk Knob (498150, 5083680). (Answers in Appendix D.)

---

### 15. Orienting the Map

An **oriented** map is turned so that its north matches the world's north. Everything on the map then lies in the same direction as the real thing. It's the single biggest help in reading terrain, and it takes ten seconds with a compass.

#### With a compass (the quick way)

1. Set the bezel to **N (0°) at the index line**.
2. Lay the compass on the map with an **edge of the baseplate along a north–south line** (a grid line or a map edge), direction-of-travel arrow toward the top of the map.
3. **Turn the map and compass together** until the needle points at the right place:
   - If your compass has **adjustable declination** set for the area, turn until red is in the shed (the needle sits in the orienting arrow).
   - If it doesn't, turn until the red end points at **your declination on the bezel's dial**: with 11° E declination, the needle points at 11° (just right of N); with 13° W, it points at 347° (just left of N). Many compasses print small declination ticks inside the housing for exactly this.

The map is now oriented. Don't turn it again; turn yourself around it.

> [!NOTE]
> **Why the needle "misses" north.** On an oriented map, map north points at true north, but the needle points at magnetic north, which (in the western US) is several degrees east of true north. So on an oriented map the needle sits a little east of the map's north lines. That angle is the declination, and §17 explains it properly. If you just want a rough orientation, ignoring a declination of a few degrees is fine; ignoring 15° isn't.

#### Without a compass (terrain orientation)

If you can see and identify two features, such as the lake ahead and the peak to your right, turn the map until the lake on the map points at the real lake and the peak on the map points at the real peak. This **terrain orientation** is often faster than using the compass and builds the skill you need most: matching map to ground.

#### Why bother

With an oriented map, "the trail turns left at the creek" on the map really is to your left. You can glance between map and ground without mental rotation, which is when mistakes creep in, especially when you're tired, cold or in a hurry.

> **Try It Yourself (10 mins):** Take a map of your neighborhood or a park outside. Orient it first by terrain (line up two streets or buildings), then check with the compass. How far apart were the two? Walk a block with the map oriented and notice how often you'd otherwise have turned it.

---
### 16. Taking a Bearing from the Map, and Following It on the Ground

This is the core compass skill: measure a direction on the map at home or on a rock, then walk it through the woods. There are three moves on the map, one correction, and one move on the ground.

![Three panels on a gridded map: first, a compass baseplate edge laid from "here" to "there" with the arrow toward "there"; second, the bezel turned so its orienting lines run parallel to the map's north-south grid lines; third, the bearing read at the index line, 41 degrees, with a reminder to correct for declination](figures/fig10_map_bearing.svg)

*Figure 5. Taking a bearing from the map. The needle plays no part in this step; the map's grid lines do all the work.*

#### On the map

1. **Line up the edge.** Place a long edge of the baseplate on the line from where you are to where you're going, with the **direction-of-travel arrow pointing toward the destination**. (For a short leg, extend the line with a pencil or use the edge's length.)
2. **Turn the bezel** until the **orienting lines are parallel to the map's north–south lines**, with the bezel's N toward the top of the map (north). Ignore the needle completely; the map doesn't have to be oriented for this.
3. **Read the bearing at the index line.** This is a **map bearing** (true or grid, depending on which lines you used).
4. **Correct for declination** (§18) to get the magnetic bearing you'll walk, unless your compass has adjustable declination set, in which case you're already done.

#### On the ground

5. **Hold the compass level in front of you and turn your body until red is in the shed.** The direction-of-travel arrow now points along your bearing.
6. **Sight along the arrow and pick a target**: a distinctive tree, rock or snag on that line, as far away as you can still recognize it.
7. **Put the compass down (mentally) and walk to the target.** You don't need to stare at the needle while you walk; you've transferred the bearing to a landmark. At the target, repeat steps 5 to 7.

This "aim, walk, repeat" method keeps you on line through forest, around small obstacles and over uneven ground. Staring at the compass while walking is slower and less accurate, and you'll trip.

#### When there's nothing to aim at

In fog, darkness, snow or dense uniform forest there may be no target to pick. Two tricks:

- **Leapfrog with a partner.** Send a partner ahead along the bearing until they're nearly out of sight, steer them left or right onto the line ("left... left... stop"), then walk to them. Repeat. Slow, but very accurate, and it's the standard method in whiteout.
- **Back-sight.** Turn around and check the back bearing to a feature you just left. If your back bearing is off, so is your forward line.

#### Going around an obstacle

If a pond, cliff or thicket blocks your line, you have options. The best is usually to **pick a target on the far side** that's on your line and visible, walk around any convenient way, and resume from the target. If you can't see across, use the **box detour**: turn 90°, count paces until you clear the obstacle, walk your original bearing until you're past it, turn 90° back the other way, and walk the *same* number of paces to return to your line. Then turn back onto your bearing.

#### The reverse: from ground to map

Sometimes you see a feature and want to find it on the map, or draw a line on the map toward something you can see.

1. Point the direction-of-travel arrow at the feature and turn the bezel until red is in the shed. Read the **magnetic bearing**.
2. Convert it to a **map bearing** (§18; with adjustable declination set, skip this).
3. Put the compass on the map with an edge on your position (if you know it), and **turn the whole compass** (not the bezel) until the orienting lines are parallel to the map's north lines with N at the top. The edge now points along the line toward the feature.

You'll use this again for resection in §38, where you find your own position from two known features.

> **Try It Yourself (30 mins, in a park):** Mark a start point (a tree, a bench). Walk 50 paces on a bearing of 060°, then 50 paces on 180°, then 50 paces on 300°. If you did it perfectly you're back at the start (you walked an equilateral triangle). How far off are you? Do it again, this time picking targets on each line. Most people improve a lot on the second try. (Do this with a friend and an adult's OK if you're under 18; avoid roads.)

---

### 17. Magnetic Declination: Three Norths

Your compass doesn't point to the North Pole. It points to **magnetic north**, the direction the Earth's magnetic field pulls the needle where you're standing. The angle between true north and magnetic north is called **magnetic declination** (pilots and sailors call it **variation**). It's the most important correction in map-and-compass work, and the one people get backward most often.

![Two diagrams. Left: east declination, with the red MN arrow 11 degrees to the right of the true north line; caption reads compass equals map minus 11 degrees. Right: west declination, with MN 13 degrees to the left of true north; caption reads compass equals map plus 13 degrees](figures/fig04_declination.svg)

*Figure 6. East declination (magnetic north is east of true north) and west declination (magnetic north is west of true north).*

#### The three norths

- **True north (TN):** the direction to the geographic North Pole along a meridian. Map edges and latitude/longitude lines point to it. On map diagrams it's marked with a star (for Polaris).
- **Grid north (GN):** the direction of the vertical lines of the map's grid (UTM). Because a flat grid is laid over a round Earth, grid north differs slightly from true north except at the center of each UTM zone; on US maps the difference is usually small (a degree or two at most). The declination diagram on the map tells you how much.
- **Magnetic north (MN):** where your compass needle points. It differs from true north by the local declination, which depends on **where you are** and **when**.

#### How big is it?

Declination varies a lot across the US. In December 2026, according to NOAA's World Magnetic Model (WMM2025), it's roughly:

| Place | Declination (late 2026, approx.) |
|---|---|
| Juneau, Alaska | 17.5° E |
| Seattle, Washington | 15° E |
| Yosemite, California | 12° E |
| Bozeman, Montana | 11° E |
| Denver, Colorado | 7.5° E |
| St. Louis, Missouri | 2° W |
| Chicago, Illinois | 4° W |
| Atlanta, Georgia | 5.5° W |
| New York City | 12.5° W |
| Bangor, Maine | 15° W |

The line of **zero declination** (the **agonic line**) currently runs roughly north–south through Minnesota, Iowa, Missouri, Arkansas and Louisiana, near 93° W. West of it, declination is east; east of it, declination is west. Near the agonic line you can almost ignore declination. In Seattle or Maine, ignoring it puts you 15° off, which is about 270 meters sideways for every kilometer you walk.

> [!IMPORTANT]
> **Get the current value from NOAA, not from memory or an old map.** NOAA's National Centers for Environmental Information (NCEI) runs free online magnetic field calculators (search for "NOAA magnetic declination calculator"). Enter your location and date and it gives the declination from the current World Magnetic Model. WMM2025 was released in December 2024 and is valid until late 2029. The values in the table above are rounded examples for planning, not for navigation.

#### Why it changes

The Earth's magnetic field is generated by moving molten iron in the outer core, and it drifts. The north magnetic pole has wandered across the Canadian Arctic toward Siberia over the past century, and declination at any given place changes by a fraction of a degree per year. Across most of the US today it changes by roughly 0.1° to 0.2° per year. That sounds tiny until you use a 25-year-old map: the declination in its margin can easily be 3° to 5° out of date. NOAA also notes that magnetic storms can temporarily shift the field, mostly at high latitudes, and that local rocks (iron-rich ones especially) can cause local anomalies the model doesn't know about.

#### Where it comes from on your map

USGS maps print a **declination diagram** in the margin showing TN, GN and MN, with the angles between them and the **year** the magnetic value applies to, measured at the center of the map. Section 18 shows how to use it, and why you should usually replace its number with a current one.

> **Try It Yourself (10 mins):** Use NOAA's online declination calculator to find the current declination at your home and at a park you'd like to hike in. Is it east or west? Then compare it with the year and value in the declination diagram on the USGS map you downloaded in §5. How much has it changed?

---

### 18. Correcting for Declination (Without Getting It Backward)

This is the arithmetic that trips up everyone at least once. Let's make it impossible to get wrong.

#### The rule

Write east declination as a positive number and west declination as a negative number. Then:

$$
\text{magnetic bearing} = \text{true bearing} - \text{declination}
$$

$$
\text{true bearing} = \text{magnetic bearing} + \text{declination}
$$

That's the whole thing. With **11° E** (declination $= +11$): a map bearing of 060° becomes a compass bearing of $060 - 11 = 049°$. With **13° W** (declination $= -13$): a map bearing of 060° becomes $060 - (-13) = 073°$.

The old memory aid says the same: going from map to compass, **"East is least, West is best"**: subtract east declination, add west declination. Going from compass to map, do the opposite. The U.S. wildland fire training materials (NWCG) teach exactly this.

#### Sanity check: draw it

If you ever doubt the sign, sketch Figure 6. With east declination, magnetic north is *clockwise* from true north. A direction measured from a starting line that's already rotated clockwise comes out a *smaller* number. So the magnetic bearing is smaller ("least"). Twenty seconds with a pencil beats a wrong guess.

#### Adjustable declination: do it once, then forget it

Compasses with **adjustable declination** let you rotate the orienting arrow relative to the bezel's degree marks (usually with a tiny screw or key). Set it to your local declination (east or west, check the manual for which way), and from then on:

- Red in the shed means the direction-of-travel arrow points along the **true** bearing on the bezel.
- You take bearings from the map and follow them **directly**, with no arithmetic.
- You orient the map by simply putting red in the shed with the baseplate along a north line.

Check the setting at home before each trip to a new area: a compass left at Seattle's 15° E is about 30° wrong in Maine.

#### Using the declination diagram on the map

![A map-margin declination diagram: a star for true north at the top of a vertical line, a GN line almost on top of it labeled 0.1 degrees, and a red MN arrow labeled 14.5 degrees to the east, with the note "UTM grid and 2001 magnetic north declination at center of sheet"](figures/fig05_declination_diagram.svg)

*Figure 7. The declination diagram from the margin of the (fictional) Larch Creek map, printed in 2001.*

This map says that in 2001, magnetic north was 14.5° east of true north, and grid north was 0.1° west of true north (small enough to ignore). If you trusted the diagram in 2026 you'd use 14.5° E. NOAA's calculator for the same spot in December 2026 gives **11.0° E**. The 3.5° difference doesn't sound like much, but over a 2-kilometer leg it puts you about 120 meters off line, enough to miss a small lake in fog.

> [!WARNING]
> **The declination printed on a map is only correct for the year printed next to it.** USGS itself suggests using a current calculator if the map's declination date is more than about 15 years old. Get the current number from NOAA before every trip to a new area, and write it in big letters on your map.

#### Grid north, if you care

When you line up the orienting lines with the UTM grid instead of the map edge, you measure a **grid bearing**, not a true one. The difference is the grid–true angle on the declination diagram, usually less than a couple of degrees and often negligible for hiking. If you want to be exact, use the **grid–magnetic angle** (the angle from GN to MN) in place of the declination. On the Larch Creek map that's $11.0 + 0.1 = 11.1°$, which rounds to the same 11°. This guide treats Larch Creek grid bearings as true bearings.

> **Try It Yourself (15 mins):** Declination is 11° E. (a) Convert map bearings of 344.6°, 359°, and 005° to magnetic. (b) Your compass reads a magnetic bearing of 200° to a peak. What's the map bearing? Now declination is 14° W: (c) convert a map bearing of 090° to magnetic; (d) convert a magnetic bearing of 350° to a map bearing. (e) How far off line would a 4° declination error put you after 1.5 km? (Answers in Appendix D.)

---

### 19. Compass Errors and How to Avoid Them

A compass is simple, which means its errors are simple too. Most of them come from people, not physics.

#### The big four mistakes

1. **The 180° error: following the white end.** You put the white (south) end of the needle in the shed and walk exactly the wrong way. Every navigator does it once. Fix: always say "red in the shed" out loud for a while, and sanity-check against the sun or the terrain ("the lake should be downhill and north of me, and I'm heading uphill toward the sun at noon").
2. **Declination backward or missing.** Section 18. Fix: adjustable-declination compass, or write the corrected bearing on the map in advance.
3. **Turning the bezel when you meant to turn the compass** (or the reverse), especially when plotting a bearing on the map. Fix: say what you're doing: "bezel stores the number; body or baseplate does the pointing."
4. **Taking the bearing with the arrow pointing backward** along the line (from destination to start). You get the back bearing. Fix: arrow always points where you're *going*.

#### Interference

- **Magnets and steel.** Phones (speakers and some cases have magnets), magnetic phone mounts, car bodies, trekking poles, belt buckles, knives, wire fences, rebar and power lines can deflect the needle. Step a few meters away from vehicles and fences and keep the phone in a different pocket.
- **Reverse polarity.** Strong magnets can remagnetize the needle so it points south. If your compass disagrees with another compass by about 180°, or with the sun by a lot, stop using it and replace it; reports differ on whether re-magnetizing at home is reliable.
- **Local magnetic anomalies.** Some rocks (iron-rich basalt, magnetite deposits) and old mine areas can bend the needle by several degrees or more in small areas. If bearings suddenly stop making sense in one spot, move and try again, and lean on terrain association.

#### Physical issues

- **Not level.** A tilted compass lets the needle drag on the housing. Hold it flat.
- **Wrong needle zone.** The Earth's field also dips downward (steeply at high latitudes). Needles are balanced for the dip in a particular region, so a compass bought in North America may drag in the southern hemisphere. Some makers sell "global" needles that handle this; if you travel far, check.
- **Bubbles.** A small bubble in cold weather or at altitude usually doesn't matter; a large one that touches the needle means it's time for a new compass.
- **Electronic compasses.** Phone and watch compasses use a magnetometer that needs calibration and is easily confused by nearby magnets (including the phone's own case). They're handy as a cross-check, not a replacement.

> [!TIP]
> **Trust the compass over your gut, but trust the terrain over both.** People feel sure the compass is broken far more often than it is. But if the compass and the terrain disagree after you've checked for interference and mistakes, the terrain usually wins. Stop and work out why.

> **Try It Yourself (10 mins):** Put your compass on a table and note where the needle points. Slowly bring your phone toward it from 50 cm away and watch for the distance where the needle starts to move. Do the same with a steel spoon or a set of keys. (Don't touch the compass with the phone; you don't want to test the reverse-polarity effect for real.)

---
## Part 4: The Navigator's Toolbelt

### 20. Pace Count: Measuring Distance with Your Feet

A compass tells you which way. Something has to tell you **how far**, and when you can't see your target, that something is your own feet. A **pace count** is how many steps you take to cover 100 meters.

#### Calibrate it

1. Find or measure a flat 100-meter course (a running track's straightaway, a measured trail section, or a distance you measure with a phone app on an open field and check twice).
2. Walk it at your normal hiking pace with your normal pack. Count every time your **left** foot touches the ground (a **double pace**). Counting every other step halves the numbers and the mistakes.
3. Walk it three or four times and average. Most adults land somewhere around 60 to 70 double paces per 100 m on flat ground, but yours is the only number that matters.
4. Then repeat on a hill (up and down), on rough ground, and in brush. Your count goes **up** on climbs, in brush, in snow, in the dark, and when you're tired.

| Ground | Example pace count (double paces per 100 m) |
|---|---|
| Flat trail | 64 |
| Moderate uphill | 75 to 80 |
| Moderate downhill | 68 to 72 |
| Brush or rough off-trail | 75 to 90 |

*Example numbers for one person; calibrate your own.*

#### Keep track

Counting to a few hundred in your head while also navigating is error-prone. Tally each 100 m with **pace beads** (a cord with sliding beads, sometimes called ranger beads), by moving a pebble from one pocket to another, or with tally marks on your map card. Write the leg distance and the expected count before you start: "Leg 2: 420 m, about 300 double paces."

#### Time is a pace count too

On trails, **time** is often easier than counting. If you know you're moving at about 4 km/h on this kind of trail, then 15 minutes is about 1 km. Note the time at each known point. Combine both: pace for short, critical legs; time for long, easy ones.

> **Try It Yourself (30 mins):** Calibrate your pace count on a measured 100 m: flat three times, then on the steepest nearby hill both ways. Write the numbers on a strip of tape and stick it on your compass baseplate. (Answers vary; there's a worked example in Appendix D.)

---

### 21. Dead Reckoning

**Dead reckoning** means working out where you are from where you started, which way you went, and how far. It's what sailors did for centuries before satellites, and it's what you do in fog or featureless forest: bearing plus pace count equals position.

#### How errors grow

Every step adds a little error, and the errors accumulate. The useful rule of thumb is the **1-in-60 rule**: an error of 1° puts you about 1 unit off to the side for every 60 units you travel (about 17 m per kilometer).

![Three lines fanning out from a start point toward a target 1,000 meters away: 2 degrees off ends 35 meters to the side, 5 degrees off ends 87 meters to the side, and 10 degrees off ends 176 meters to the side](figures/fig06_one_in_sixty.svg)

*Figure 8. Small bearing errors become big misses with distance. The side error is distance × tan(error).*

The exact side error is $d \tan(\text{error})$. A careful navigator with a baseplate compass might hold 2° to 3° in good conditions; distance error from pacing is often 5% to 10% or more off-trail. So over 1 km, expect to be within roughly 50 m sideways and 100 m along the line. That's why dead reckoning works best in **short legs that end at something you can recognize.**

#### Making it work

- **Keep legs short** in poor visibility: a few hundred meters to a recognizable feature, then reset.
- **Write the plan down**: bearing, distance, expected count, and what you'll see on arrival (and what you'll see if you overshoot).
- **Aim at big targets**: a lake, a ridge, a stream, a road, not a single boulder.
- **Use features to reset errors**: every time you reach a known point, your error drops back to near zero. This is the reason for attack points (§23).

> **Try It Yourself (10 mins):** (a) Using $d\tan(\text{error})$, how far off line are you after 2.07 km with a 3.5° error? With a 1° error? (b) A leg is 650 m. Your pace count off-trail is 78 per 100 m. What count do you expect at the end? (Answers in Appendix D.)

---

### 22. Terrain Association

**Terrain association** means navigating by matching the land you see to the contours on the map. It's the most powerful navigation skill there is, it works without any device, and it's how good navigators spend most of their time. The compass and the pace count are for when terrain alone isn't enough.

#### The habit: predict, then confirm

Before each leg, read the map and describe what the next stretch should look like, in order:

> *"Leaving the junction, the trail stays on the north bank with the creek on my left. In about 600 m a side stream comes in from the right; then the valley narrows and the trail climbs above the creek for about 200 m..."*

Then walk it and tick off each feature. When something you predicted doesn't appear, or appears in the wrong place or facing the wrong way, **stop and figure out why** before you go on (§2).

#### What to read

- **Slope direction (aspect):** which way the ground falls away. Point your compass downhill; if the map says the slope you're on should face south and the compass says it faces west, you're not where you think.
- **Slope steepness and shape** (§8, §10): gentle, steep, convex, concave.
- **Major landforms**: are you on a spur, in a draw, on a ridge, in a saddle?
- **Water**: which way streams flow (always check), where they join.
- **Elevation** (with an altimeter, §26): combine with slope direction and you can often pin yourself down to one spot.
- **Vegetation and human features**: useful but less reliable (they change).

#### Collecting and checking features

A **collecting feature** is one you pass on the way that confirms you're on track ("the side stream, right on time"). A **check feature** you plan in advance at a decision point ("when the slope starts to flatten, I should be 100 m below the saddle"). A **catching feature** (§23) tells you you've gone too far.

> [!TIP]
> **Say the "wrong" answer too.** For each leg, also predict what you'd see if you'd made the most likely mistake. "If I've drifted west, the slope will start falling away to the southwest and I'll see the cliffs below me." Now you're watching for both stories, and you'll notice the wrong one early.

> **Try It Yourself (20 mins):** On Figure 11 (§29), write a terrain description for walking from the trail junction straight up to the saddle: which way the slope faces, what landform you're in, roughly how many contour lines you'll cross, and what the ground does as you approach the saddle. Then write what you'd see if you were mistakenly in the *other* draw to the west. (A sample answer is in Appendix D.)

---

### 23. Handrails, Catching Features, Attack Points, and Aiming Off

These four tricks turn "walk 2 km through the woods and hit a tiny target" into a series of easy, nearly foolproof steps. They're the heart of practical navigation, and orienteers use them in every race.

#### Handrail

A **handrail** is a linear feature that runs roughly along your route: a trail, stream, ridge crest, valley floor, lakeshore, fence or power line. Follow it like a handrail on a staircase, and you can't drift off line. It's the cheapest navigation there is: no bearing, no counting, just "keep the creek on my left."

#### Catching feature (backstop)

A **catching feature** is a linear feature that lies **across** your route, just past your destination, that tells you you've gone too far. "If I reach the stream, I've overshot the campsite by 200 m." Every leg should have one, and in poor visibility you should know it before you start. A good catching feature turns a dangerous mistake (wandering on past the target) into a small one.

#### Attack point

An **attack point** is a big, easy-to-find feature close to a small, hard-to-find target. Instead of navigating 2 km straight to a small pond, you walk easily to the obvious trail junction 300 m from it (the attack point), then do a careful, short compass-and-pace leg from there. Your dead-reckoning error over 300 m is a fraction of the error over 2 km.

#### Aiming off

When your target is **on** a linear feature (a bridge on a stream, a trail junction on a road, a lake outlet), aiming straight at it is a trap: you'll hit the line a little left or right, and you won't know which way to turn. Instead, **aim deliberately to one side**. Then when you hit the line, you know exactly which way to go.

![Left: a direct aim at a bridge on a stream, with a gray cone showing that you'll hit the stream somewhere on either side of the bridge. Right: aiming deliberately to the left of the bridge, hitting the stream left of it, then turning right along the stream to the bridge](figures/fig07_aiming_off.svg)

*Figure 9. Aiming off. A deliberate error you know about beats a random one you don't.*

How much to aim off? Enough that your normal error can't put you on the wrong side. With a 2° to 3° compass error over a kilometer, about 5° to 10° (roughly 100 to 175 m at 1 km) is plenty. The Bluebell Lake scenario (§33) aims off by 10°.

```mermaid
flowchart TD
    A["Big leg: start to target"] --> B["Follow a handrail to an attack point"]
    B --> C["Short compass leg from the attack point"]
    C --> D{"Target on a line feature?"}
    D -->|"Yes"| E["Aim off to one side, then turn along the line"]
    D -->|"No"| F["Count paces, watch for the target"]
    E --> G["Catching feature beyond: turn back if you reach it"]
    F --> G
```

> **Try It Yourself (15 mins):** On any topo map, plan a route between two points 2 to 3 km apart and mark: one handrail, one attack point, one catching feature, and one place where you'd aim off (and which way). Swap with a friend and critique each other's plans.

---

### 24. Route Planning: Distance, Elevation Gain, and Time

Good navigation starts at the kitchen table. Most epics don't come from bad compass work; they come from plans that were too long for the daylight, the weather or the group.

#### Estimating time with Naismith's rule

In 1892, the Scottish mountaineer William Naismith suggested a simple formula that's still the standard starting point:

> **Allow 1 hour for every 3 miles (5 km) of horizontal distance, plus 1 hour for every 2,000 feet (600 m) of climbing.**

In symbols, with distance $d$ in km and ascent $a$ in meters:

$$
t \approx \frac{d}{5} + \frac{a}{600} \ \text{hours}
$$

It assumes fit walkers on reasonable ground with short breaks not counted. Adjust it:

- **Off-trail, brush, snow, scree or boulders:** add a lot. Doubling the distance part is not unusual in thick brush.
- **Steep descents** aren't free: they're slow on rough ground and hard on knees. Naismith ignores descent; some later refinements add time for steep downhill.
- **Groups, kids, heavy packs:** plan for the slowest member, not the fastest. Families with small children often move far slower than Naismith assumes, so time a short local hike first and plan from that.
- **Breaks:** add them separately (10 minutes per hour is a common allowance) plus a long lunch.
- **Navigation stops** in poor visibility take time too.

Your own numbers beat any formula. Record a few hikes with a GPS track and compare actual times to Naismith's estimate; you'll quickly learn your personal correction factor. (Britain's Ordnance Survey has said it's working on models fitted to real walkers' data for exactly this reason.)

#### Turnaround time and daylight

Pick a **turnaround time** before you leave, based on sunset, weather and the time it takes to get back, and stick to it even if the goal is close. Look up sunset for the date, remember that forests and deep valleys get dark earlier than the sunset time, and keep at least an hour of buffer.

#### A planning checklist

```mermaid
flowchart TD
    A["Pick objective and route"] --> B["Measure legs: distance and climb"]
    B --> C["Estimate time: Naismith plus adjustments"]
    C --> D["Check daylight, weather, closures, permits"]
    D --> E["Plan legs: handrails, attack points, catching features"]
    E --> F["Bearings with declination; write them on the map"]
    F --> G["Bail-out options and turnaround time"]
    G --> H["Trip plan to a contact; offline maps downloaded"]
```

> [!NOTE]
> **Check conditions with the land manager.** Ranger stations and agency websites post closures, fire restrictions, washed-out bridges and permit rules. The National Weather Service forecast for the specific area (not the nearest town) matters too, especially for thunderstorms and fog in mountains. *The Pro Enough Guide to Camping & Backpacking* goes deeper on trip planning.

> **Try It Yourself (15 mins):** Use Naismith's rule: (a) 12 km with 800 m of climbing; (b) 7 miles with 2,500 ft of climbing. (c) For (a), your group is moving at two-thirds of Naismith's speed and wants 10 minutes of rest per hour plus a 30-minute lunch. If you start at 9:00 a.m., when do you finish? (Answers in Appendix D.)

---
### 25. GPS and Phone Navigation Done Right

Your phone is probably the most capable navigation device you own. Used well, it makes everything in this guide easier. Used badly, it walks you confidently into trouble.

#### How it works (and what it doesn't need)

Your phone's location comes from **satellite navigation receivers** that listen to GPS and other systems (Galileo, GLONASS, BeiDou). Receiving those signals needs **no cell service and no data**. In airplane mode, modern phones still determine their position from satellites. What *does* need a connection is downloading the **map** under the blue dot. That's the most common failure: a phone that knows exactly where it is, showing a blank gray screen.

Outdoors with a clear sky, phones are typically accurate to within a few meters. Accuracy drops in deep canyons, dense wet forest and next to cliffs, where signals bounce. Most apps show an accuracy circle; take it seriously. Elevation from satellites is noticeably less precise than horizontal position.

#### Offline maps: the non-negotiable step

Before you leave home, on Wi-Fi:

1. **Download the map area** in your app, with a generous margin around the route (bail-out routes, neighboring valleys).
2. **Choose a topographic layer** with contours, not just a street map.
3. **Test it:** put the phone in airplane mode, close the app, reopen it, and zoom in on the route. If you see contours and trails, you're good.

Popular topo apps include **CalTopo** and **Gaia GPS** (strong planning tools, offline topo layers, both with paid tiers for offline use) and **Avenza Maps** (loads georeferenced PDFs, including free USGS US Topo GeoPDFs and many agency maps, and shows your position on them). Features and pricing change, so check the current versions. Many land agencies publish official maps for Avenza.

#### Battery: your real limit

- Turn on **airplane mode** (satellite positioning still works) and low-power mode.
- **Dim the screen** and lock it between checks. The screen uses far more power than the GPS.
- **Keep it warm.** Cold drains lithium-ion batteries quickly; carry the phone in an inside pocket in winter.
- Recording a **track** all day costs battery; it's worth it for retracing your steps, but know the cost.
- Carry a **power bank and cable**, and start at 100%.

#### Use it like a navigator

- **Check, don't follow.** Glance at your position at junctions and decision points, then put the phone away and look at the land. People who walk while watching the blue dot miss the terrain, the trail and the rock in front of them.
- **A route line is not a safe line.** An app will happily draw a straight line across a cliff band. Read the contours under it.
- **Know how to read your coordinates** (§11–12) and share them in an emergency.
- **Waypoints** for key points (car, junction, campsite, the off-trail turnoff) make the return trip easy.

#### Layering: phone, paper, compass

```mermaid
flowchart LR
    A["Phone with offline topo"] -->|"dead battery or broken"| B["Paper map and compass"]
    B -->|"fog, dark, no features"| C["Bearings, pace count, handrails"]
    A -->|"quick position check"| D["Confirm on paper map"]
    D --> A
```

Carry the paper map **open to your area** and use it alongside the phone, not buried at the bottom of the pack. If you've been following along on paper, losing the phone is an inconvenience. If you haven't, it's a crisis.

#### Dedicated GPS units and watches

Handheld GPS units and GPS watches earn their keep on long trips: batteries that last days, buttons that work with gloves and in rain, and toughness. Some include satellite messaging. They have the same blind spots as phones (they need maps loaded and a person who can read them). For most day hikers, a phone with offline maps plus a power bank is enough.

> **Try It Yourself (20 mins):** Install a topo app, download an offline area for a park near you, switch to airplane mode, and go for a walk. Drop a waypoint at the start, record a track, and at three points read your coordinates in two formats. At home, check how much battery the walk used per hour.

---

### 26. Altimeters

An **altimeter** tells you your elevation. Combined with a topo map, that's a surprisingly powerful position fix: if you're on a trail or a ridge and you know your elevation, there's often only one place on the map you can be.

#### Barometric vs GPS altitude

- **Barometric altimeters** (in many watches, GPS units and phones) measure air pressure, which falls as you climb: near sea level, about 1 hectopascal (hPa, the same as a millibar) for every 8 m (27 ft) of height, and a little more height per hPa as you go higher. Pilots use the same relationship: roughly 1 inch of mercury per 1,000 ft near sea level.
- **GPS altitude** comes from the satellites. It doesn't drift with weather, but it's less precise than horizontal position, often off by tens of meters.

#### Weather is the catch

A barometric altimeter can't tell the difference between climbing and the weather changing. When a low-pressure system moves in, pressure drops and your altimeter "climbs" even while you sit still. A pressure change of 3 hPa over a few hours, which is ordinary weather, shows up as roughly 25 m (80 ft) of fake altitude change. (Turned around, the same effect makes a stationary altimeter a crude barometer: a steady "rise" overnight in camp means falling pressure, often a sign of incoming weather.)

#### Calibrate often

Reset the altimeter whenever you're at a **known elevation**: the trailhead (from the map or a sign), a summit, a saddle, a lake, a marked benchmark. Many devices can also calibrate to GPS altitude or to a known sea-level pressure. Calibrate at the start and at every known point; between calibrations, assume growing error.

#### Navigating with it

- **On a linear feature** (a trail, ridge or stream), elevation gives you the position along it: "I'm at 6,200 ft on the spur, so I'm here."
- **Contour + aspect:** "I'm at 6,400 ft on a slope that faces southwest" narrows the possibilities a lot.
- **Finding a turnoff:** "The faint path to the lake leaves the trail at 5,800 ft" is easier to catch than a distance.

> **Try It Yourself (15 mins):** If your phone or watch has a barometric altimeter, calibrate it at home using a topo map elevation, then leave it on a table for a day and note the reading every few hours. Compare the drift to the weather forecast's pressure trend. (Many phone weather or compass apps show pressure too.)

---

### 27. Navigating in Poor Visibility and at Night

Fog, whiteout, heavy rain and darkness take away the thing navigators rely on most: seeing the terrain. Everything still works, but slower, more carefully, and with more margin.

#### Before it happens

- **Plan legs with good handrails and catching features**, especially for the return trip.
- **Write the bearings and distances on the map** at home, so you aren't doing arithmetic with cold fingers in the wind.
- **Know your bail-out**: the simplest route back to a trail or road if things go badly.
- **Set a turnaround time** that leaves daylight in the bank.

#### When the fog rolls in

```mermaid
flowchart TD
    A["Visibility drops"] --> B["Stop and fix your position now, while you still can"]
    B --> C{"Can you reach a handrail or known point easily?"}
    C -->|"Yes"| D["Go there first"]
    C -->|"No"| E["Short legs: bearing, pace count, leapfrog"]
    D --> F["Continue only if the remaining legs have catching features"]
    E --> F
    F --> G{"Still unsure or worsening?"}
    G -->|"Yes"| H["Turn back on known ground, or stop and wait"]
    G -->|"No"| I["Proceed, checking every leg"]
```

- **Fix your position before the view disappears.** The moment visibility starts dropping, take a careful look, mark your position, and note bearings to anything you can still see.
- **Shorter legs**, more frequent checks, and leapfrogging with a partner (§16).
- **Stay together.** Keep the group within sight and voice; agree on whistle signals.
- **Don't chase small targets.** Aim at big features and use catching features generously.
- **Turning back on a known route is always a good option.**

#### At night

- **A good headlamp and spare power** are mandatory once a day hike might run late. A red-light mode helps preserve night vision for reading the map without blinding your partners.
- **Distances feel longer and features look different** in a headlamp beam; trust your pace count more than your feelings.
- **Pick targets with the light**: a reflective tree or rock 20 to 30 m ahead on your bearing.
- **Trails are much easier than off-trail** in the dark. If you have a choice, get to a trail or road before dark and follow it.
- If you can't navigate safely, **stopping for the night** in a sheltered spot is a legitimate choice, much better than walking off a cliff. *The Pro Enough Guide to Wilderness Survival* covers an unplanned night out.

> [!WARNING]
> **Whiteout and high, exposed terrain are a different league.** In whiteout on snow you may not be able to tell up from down, and cornices and cliffs disappear. If your trip could meet those conditions, take a course with an experienced instructor first, and turn back early.

> **Try It Yourself (30 mins, with an adult if under 18):** On a familiar park trail at dusk, walk a short loop you know well using only a headlamp, your map and compass, and your pace count. Note how much your pace count changes and how different familiar junctions look. Stay on trails and keep it short.

---

### 28. Natural Navigation: Sun, Stars, and Honest Limits

Long before compasses, people navigated by the sky and the land. These methods are fun, good backups, and great for building a sense of direction. They are also much less precise than a compass, and some popular tricks are myths. Here's what works, how well, and what doesn't.

#### The sun

- **Sunrise and sunset:** the sun rises *roughly* in the east and sets *roughly* in the west. Exactly due east and west only happens near the equinoxes (March and September). At mid-northern latitudes in summer, it rises well north of east and sets well north of west; in winter, well south. The difference can be 30° or more. Rough direction only.
- **Solar noon:** for anyone north of the Tropic of Cancer (all of the lower 48 states), the sun is **due south** when it's highest in the sky. That moment is called solar noon, and it is usually **not** 12:00 on your clock: daylight saving time, your position within your time zone, and the seasonal wobble known as the equation of time (up to about 16 minutes) all shift it. During daylight saving time, solar noon in most of the US falls somewhere around 12:30 to 1:45 p.m., depending on where you are in your time zone; weather and almanac sites list the exact time for your location.
- **The shadow-stick method:** put a straight stick upright in level ground, mark the tip of its shadow, wait 15 to 30 minutes, and mark the tip again. The line from the first mark to the second runs roughly **west to east**. It works best within a couple of hours of solar noon and is only approximate; think "good to 10 or 20 degrees," not precise.
- **The watch method** (pointing the hour hand at the sun and bisecting the angle to 12) is commonly taught, but it depends on time zone, daylight saving and latitude, and gets worse near noon and in summer. Treat it as a curiosity, not a tool.

#### The North Star

In the northern hemisphere, **Polaris** (the North Star) sits within about 0.7° of the north celestial pole, so it's the best natural pointer to true north there is. It isn't the brightest star in the sky (many people assume it is); it's moderately bright and sits alone in a fairly empty patch.

![A schematic star chart: the seven stars of the Big Dipper, with a dashed line from Merak through Dubhe (the two stars at the front of the bowl) extended about five times their separation to Polaris; a line straight down from Polaris to the horizon marks true north](figures/fig08_polaris.svg)

*Figure 10. Finding Polaris with the "pointer stars" of the Big Dipper. Not to scale.*

Find the **Big Dipper**, follow the two stars at the front edge of its bowl (Merak to Dubhe) about **five times** the gap between them, and you reach Polaris. Drop straight down to the horizon: that's true north, within about a degree. A bonus: the height of Polaris above the horizon in degrees is approximately your latitude. In the southern hemisphere there's no bright pole star; navigators use the Southern Cross and its pointers to estimate south. *The Pro Enough Guide to Astronomy & Astrophotography* covers the night sky properly, including how the sky turns around the pole.

#### Myths to retire

- **"Moss grows on the north side of trees."** Moss grows where it's damp and shaded, which can be any side of a tree depending on the slope, the canopy, nearby water, bark texture and the local climate. In wet forests it grows all the way around. There's a weak north-side tendency in some places, but it's unreliable enough to get you lost. Use a compass.
- **"Tree rings are wider on the south side."** Ring width depends on many things (slope, light, wind, neighbors); it's not a compass.
- **"Follow water downhill and you'll find people."** Streams do lead to bigger valleys, and the Forest Service lists following a drainage downhill only as a last resort, because it's often difficult and can be dangerous: drainages often end in waterfalls, cliffs and thick brush. Better to stay put if you're truly lost (§38).
- **"Walk in a straight line and you'll get out."** Without a reference, people really do walk in curves and circles. Use a bearing and targets (§16).

> **Try It Yourself (15 mins + one clear night):** (a) Do the shadow-stick method in a sunny spot and compare your east–west line with a compass (corrected for declination). How far off was it? (b) On a clear night, find the Big Dipper and Polaris, then check its direction against your compass. (c) Estimate Polaris's height above the horizon with your fist at arm's length (about 10° per fist) and compare with your latitude.

---
## Part 5: The Bluebell Lake Day Route

Time to put it all together. In this part you'll follow three hikers through one realistic day: planning an off-trail route to a lake on a topographic map, computing bearings and declination at home, navigating each leg, handling fog, catching and fixing a mistake, and getting back to the car. The place is fictional, but the map, numbers and decisions are realistic, and every number comes from the map itself, so you can check all of them.

**The team:** Maya (19), who has done the most hiking and is planning the trip; her cousin Theo (16), who's fit and fast and a little impatient; and Theo's dad, Alex, who's happy to carry the snacks and let Maya lead. It's a Saturday in late September in the northern Rockies.

### 29. The Plan at Home: Map, Route, and Trip Plan

Maya wants to reach **Bluebell Lake**, a small lake in a basin on the north side of Cougar Ridge. There's no trail to the lake. A trail runs up Larch Creek on the south side of the ridge, and the lake is about 2.8 km north of the trail as the crow flies, over the ridge.

![A fictional topographic map of the Larch Creek area with a 1-kilometer UTM grid labeled 497 to 503 thousand meters east and 5080 to 5085 thousand meters north. Larch Creek runs from west to southeast across the lower half, with a dashed trail on its north bank from a trailhead and road in the southeast to a junction. North of the creek, Cougar Ridge rises to Elk Knob in the west and Point 7101 in the east, with a saddle between them. Bluebell Lake sits in a basin north of the saddle, with an outlet stream running east. A dashed creeklet runs up a draw from the junction toward the saddle; cliffs mark the slope above the creek west of the junction; Larch Butte rises south of the creek](figures/fig12_larch_creek_map.svg)

*Figure 11. The Larch Creek map (fictional). Contour interval 40 ft, index contours every 200 ft; UTM zone 12T, 1-km grid. Reproduced at page size, so use the scale bar.*

#### Step 1: Read the whole map first

Before drawing any lines, Maya reads the map margin and then the terrain:

- **Contour interval 40 ft**, elevations in feet, 1-km UTM grid, NAD83. The declination diagram says **14.5° E in 2001** (Figure 7).
- **Larch Creek** flows **east** (the elevations drop toward the trailhead and the contour V's point west, upstream). The trail follows its north bank for about 2.7 km from the trailhead to a **junction** and continues west up the valley.
- **Cougar Ridge** runs west to east north of the creek, with **Elk Knob** (6,924 ft) at the west end, **Point 7101** in the middle-east, and a **saddle** (about 6,470 ft) between them. The saddle is the obvious low point to cross.
- A **draw** with an intermittent creeklet runs from the junction almost straight up toward the saddle. That's a perfect **handrail**.
- A second **draw** heads southwest from just below the saddle toward **cliffs** above Larch Creek. That's the trap: on the way down, the two draws start only about 200 m apart.
- **Bluebell Lake** (5,770 ft) sits in a basin north of the saddle. Its **outlet stream** runs east out of the basin, which makes it a great **catching feature**. The slopes directly above the lake's west and south shores are steep (crowded contours).

#### Step 2: Choose the route

Maya considers three options:

1. **Over Point 7101.** Shorter on the map, but about 600 ft more climbing and steep ground on the north side. No.
2. **Up the valley and around the west end of the ridge.** Long, and it ends with a traverse across unknown slopes. No.
3. **Trail to the junction, up the draw to the saddle, down to the lake outlet.** Moderate climb, a handrail most of the way up, an unmistakable saddle at the top, and the outlet stream as a catching feature. **Yes.**

![The same map with the planned route in red: the trail from the trailhead (TH) west to the junction (J), Leg 2 straight up the draw to the saddle (S), Leg 3 from the saddle north-northeast to point O on the outlet stream, then west along the stream to the lake outlet (L). A red X marked W? sits in the southwest-trending draw below the saddle](figures/fig13_larch_creek_route.svg)

*Figure 12. The planned route. W marks where the group will discover, on the way home, that they're in the wrong draw (§34).*

#### Step 3: Check the real world

Maya checks the land manager's website for closures and fire restrictions (none), the National Weather Service point forecast for the basin (morning valley fog possible, partly cloudy, 20% chance of afternoon showers), and sunset (about 7:10 p.m.). She downloads an offline topo map covering the whole map area with a margin, prints the US Topo quad at 100% scale, and puts it in a zip bag.

#### Step 4: Leave a trip plan

She texts her mom: route (trailhead, trail to junction, off-trail to Bluebell Lake via the saddle, same way back), the three names, the car and where it's parked, expected return 3:30 p.m., and "**call the county sheriff if you haven't heard from us by 7:30 p.m.**" In most of the US, the county sheriff is responsible for search and rescue, and 911 reaches them.

> **Try It Yourself (20 mins):** Using Figure 11 only, (a) describe in two sentences why the saddle is a better place to cross the ridge than Point 7101; (b) find one more possible catching feature for Leg 3 besides the outlet stream; (c) find the bail-out route from the saddle if the weather turns bad. (Answers in Appendix D.)

---

### 30. Numbers Before You Leave: Bearings, Declination, Distances, Time

Maya does the numbers at the kitchen table, where it's warm and she has a pencil, a calculator and time to double-check.

#### Declination

The map says 14.5° E (2001). NOAA's calculator for the saddle's location and the trip date gives **11.0° E**. She uses 11° and sets her adjustable-declination compass to 11° E. For the others' compasses (no adjustment), she writes magnetic bearings on the map. If she'd used the old 14.5°, every bearing would be 3.5° off: on the 2-km leg up to the saddle, that's about $2070 \times \tan 3.5^\circ \approx 127$ m sideways.

#### The legs

Grid bearings are measured on the map (or computed from coordinates, §14). On this sheet grid north is within 0.1° of true north, so she treats them as true bearings and subtracts 11° for magnetic.

| Leg | From → To | Grid bearing | Magnetic (11° E) | Distance | Climb / drop | Handrail / attack point | Catching feature | Expected double paces |
|---|---|---|---|---|---|---|---|---|
| 1 | Trailhead → Junction | (trail) | (trail) | 2.76 km | +270 ft / −25 ft | Trail and creek | Side trail at junction; trail continues west | (use time) |
| 2 | Junction → Saddle | 344.6° | **334°** | 2.07 km | +1,030 ft | Draw and creeklet | Ridge crest: ground falls ahead | about 1,700 (82/100 m) |
| 3 | Saddle → outlet stream (aimed off 10° right) | 009° | **358°** | 0.81 km | −700 ft | Saddle is the attack point | Outlet stream | about 580 (72/100 m) |
| 3b | Along stream → lake outlet | (stream) | (stream) | 0.14 km | about +15 ft | Stream | The lake | (short) |
| R1 | Lake outlet → Saddle | 179.3° | **168°** | 0.78 km | +700 ft | Slope rises to the saddle | Ridge crest | about 640 |
| R2 | Saddle → Junction | 164.6° | **154°** | 2.07 km | −1,030 ft | Saddle Draw | Larch Creek trail | about 1,500 (72/100 m) |

The direct bearing from the saddle to the lake outlet is 359.3° grid. Maya **aims off 10° to the east** (009° grid, 358° magnetic) so that in poor visibility they'll hit the outlet stream east of the lake and know to turn **left (west)** along it. Aiming east also keeps them away from the steepest slopes above the lake's south shore.

#### Time

Using Naismith's rule (§24), with about 413 m of climbing on the way out and 243 m on the way back:

| | Distance | Climb | Naismith | Adjusted (off-trail legs at half speed) |
|---|---|---|---|---|
| Out | 5.78 km | 413 m | $5.78/5 + 413/600 \approx 1.84$ h | about 2.45 h |
| Back | 5.61 km | 243 m | $5.61/5 + 243/600 \approx 1.53$ h | about 2.10 h |

Adding 10 minutes of rest per hour and an hour at the lake, the day comes to about 6.3 hours. Starting at 8:30 a.m., they should be back around 2:45 p.m. Maya sets a **turnaround time of 1:00 p.m.**: if they aren't at the lake by then, they turn back wherever they are, and in any case they leave the lake by 1:30.

#### The map card

Maya writes the magnetic bearings, distances, pace counts and catching features on the margin of the printed map in pencil, and puts the same table in a note on her phone. Theo photographs the map too.

> **Try It Yourself (25 mins):** Check Maya's numbers. (a) Compute the grid bearing and distance from the lake outlet (499240, 5084580) to the saddle (499250, 5083800). (b) Convert 009.3° grid to magnetic with 11° E. (c) If you used the 2001 declination by mistake, what magnetic bearing would you walk on Leg 2, and how far off line would you be at the saddle? (d) Re-run the "Out" Naismith estimate in imperial units: 3.59 miles and 1,355 ft of climbing. (Answers in Appendix D.)

---

### 31. Leg 1: The Trail as a Handrail

At 8:30 a.m. the three of them leave the trailhead. Maya calibrates her watch's altimeter to the trailhead elevation from the map (5,228 ft) and notes the time.

#### Thumbing the trail

The trail is an easy handrail, but Maya still thumbs the map and ticks off **collecting features**, because she wants to *know* when they reach the junction rather than notice it on the way back:

- The trail leaves the road heading west-northwest with **the creek on the left** (south), close by. *Check.*
- At about 1 km the trail is still close to the creek and climbing gently. Altimeter: 5,370 ft, matching the map. *Check.*
- At about 1.8 km, **Larch Butte** is visible back across the creek to the southeast: a rounded wooded hill. She takes a quick bearing to it as practice: 137° magnetic, which is 148° grid. On the map, a line drawn from Larch Butte at 328° (the back bearing) crosses the trail right about where she thinks they are. Altimeter 5,430 ft. *Check.*
- At 2.7 km, a dry creeklet comes down from the right (north) and crosses the trail at a small junction marked by a post with no sign. Altimeter 5,480 ft, which matches the map. Time 9:20 a.m. (50 minutes for 2.76 km, a bit faster than Naismith's estimate on easy trail). *Check.*

Theo wants to keep going ("the trail keeps going, maybe there's a better way up"), and Maya points out that the trail continues **west** up the valley, away from the saddle, and passes below the cliffs. They stick with the plan.

#### Confirming the junction

Maya doesn't rely on one clue. She uses three: **distance/time** (2.7 km in 50 min), **altimeter** (5,480 ft), and **terrain** (a draw coming down from the north with an intermittent creek, and above it, through the trees, the notch of the saddle in the ridge). She also checks her phone once: the blue dot is on the junction. Four independent checks agree. They take a five-minute break, and Maya looks back along the trail toward the trailhead so she'll recognize the junction from the other direction.

> [!TIP]
> **Two clues confirm, one clue suggests.** A post at a trail junction might be the one you want, or a different one. Pair at least two independent clues (time, distance, elevation, terrain shape, direction of the side trail) before you commit to leaving a trail.

> **Try It Yourself (10 mins):** Maya's bearing to Larch Butte from the trail at about 1.8 km is 148° grid. (a) What's the back bearing she draws from Larch Butte? (b) Why is this "one bearing plus a linear feature" fix much more accurate than a single bearing alone? (Answers in Appendix D.)

---

### 32. Leg 2: Off-Trail to the Saddle

Now the real navigation starts. The saddle is 2.07 km away at 334° magnetic and about 1,000 ft above them.

#### Setting off

Maya sets 334° on her compass, puts red in the shed and sights up the draw. The bearing runs almost exactly along the draw, which is what the map predicted, so the draw is their **handrail** and the compass is a **check**. She resets her pace count to zero and starts counting. Theo, who's faster, gets the job of picking targets and waiting at each one.

**Prediction for this leg** (from §22): "We'll walk up a shallow draw with a dry creekbed, with a spur rising on our left (west) and the slope of Point 7101 on the right. The slope gets steeper about halfway, then eases near the top. The draw fades out about 300 m below the saddle. At the saddle, the ground will rise steeply to the right (toward Point 7101) and more gently to the left (toward Elk Knob), and fall away ahead into the lake basin."

#### Checking along the way

- After about 600 double paces (about 730 m), the draw is still obvious, the creekbed is dry, and the slope has steepened. Altimeter 5,690 ft. On the map, 730 m up the line is at about 5,680 ft. *Check.*
- At about 1,150 paces (1.4 km), the draw is shallower and the altimeter reads 6,020 ft (map: about 6,020). *Check.*
- At about 1,400 paces, the creekbed fades into a grassy gully. Altimeter 6,190 ft. The map shows the draw's head at about 6,200 ft. *Check.* Maya notes: "This is where the two draws start, about 200 m apart. The other one is to our left (west) and heads southwest. On the way back, we'll need to be careful here."
- Above the draw's head there's no handrail, so they switch to pure **bearing and targets**: Theo walks ahead on 334° to a snag, then a big rock, and they leapfrog up the open slope.

#### The saddle

At about 1,680 paces, the slope eases and the ground ahead starts to fall. To the right, the ridge rises steeply toward Point 7101; to the left, more gently toward Elk Knob. Ahead, through scattered trees, they can see down into the basin and, below, the glint of Bluebell Lake. Altimeter: 6,460 ft (map: about 6,470). Time: 10:35 a.m., about 70 minutes for the leg. They recalibrate the altimeter to 6,470 ft.

This is a textbook **saddle**: high on two sides, low on two sides. Maya marks it as a waypoint on her phone and they take a break.

> [!NOTE]
> **Off-trail courtesy.** On the climb, the three of them spread out side by side on the open grassy slopes instead of walking single file, so they don't trample a new path, and they walk on rock where they can. More on this in §36.

> **Try It Yourself (10 mins):** (a) Maya's pace count up this leg was 1,680 double paces for 2,070 m. What was her actual pace count per 100 m? (b) The map predicted 82. If she'd relied on the predicted count alone and stopped at 1,700 paces, how far would she have gone? (Answers in Appendix D.)

---

### 33. Leg 3: Fog in the Basin

While they're resting at the saddle, fog starts boiling up out of the basin. Within ten minutes the lake has disappeared, and visibility drops to about 50 meters.

#### First: fix the position

They're standing at a known point (the saddle), which is the best possible place to meet fog. Maya confirms it on the map, on her phone and by terrain, and notes the time (10:50 a.m.).

#### Decide: go or turn back?

Maya runs through the questions in §27. Is the remaining leg short? Yes (about 0.8 km). Does it have a **catching feature**? Yes: the outlet stream runs east–west across the whole basin below them. Is there a hazard they could walk into? The steep slopes above the lake's south shore, which the aim-off will keep them away from. Is the weather getting dangerous? No thunder, no wind; fog in the basin was forecast as possible. Is the return route safe in fog? Yes, back to the saddle and down the draw. They decide to go, with a rule: **if they haven't hit the stream by 800 paces, they stop and reassess.**

#### Following the aimed-off bearing

Maya sets **358° magnetic**. Because there's nothing to aim at more than 50 m away, they **leapfrog**: Theo walks ahead on the bearing until he's nearly out of sight in the fog, Maya steers him onto the line, and she and Alex walk to him. Maya counts paces. They descend steadily, about 700 ft in 800 m, which is steep in places; they slow down and take a zigzag where needed, returning to the line each time.

- At about 300 paces, the slope steepens; they can hear water below. *Check.* (The map shows the contours crowding on this part of the slope.)
- At about 560 paces, they reach a small stream flowing from **left to right** (west to east). The altimeter reads about 5,760 ft. This is the outlet stream, and it's flowing the right way. *Check.*

#### Turn left

Because they aimed off to the east, the lake must be to the **west**, upstream. They turn left and follow the stream bank for about 150 m, and the fog thins enough to show flat water and a fringe of grass: **Bluebell Lake**, at 11:30 a.m. Altimeter 5,770 ft, exactly the lake's map elevation.

If they'd aimed straight at the outlet and hit the stream, they wouldn't have known whether to turn left or right. In fog, that's exactly how people wander off along the wrong bank.

> **Try It Yourself (10 mins):** (a) If Maya had aimed straight at the outlet (359.3° grid) and drifted 4° to the west, where would they have arrived relative to the outlet? Use the leg length of 780 m. (b) Why does stream direction matter as a check here? (Answers in Appendix D.)

---

### 34. The Wrong Draw: Noticing a Mistake and Relocating

They eat lunch at the lake, and at 12:30 p.m. the fog is still thick. Time to go home.

#### The return plan

Leg R1: back to the saddle on **168° magnetic**, about 640 paces and 700 ft of climbing, with the saddle as an unmistakable target (the ground stops rising and starts falling). Leg R2: from the saddle on **154° magnetic** down the Saddle Draw to the junction, about 1,500 paces. The catching feature for R2 is the Larch Creek trail, which runs across the bottom of the whole slope.

R1 goes smoothly: the slope itself guides them up, and at about 620 paces the ground levels into the saddle at 6,470 ft. *Check.* Theo, now well warmed up and keen to get down, sets off ahead.

#### How the mistake happens

Below the saddle there's no draw yet, just an open slope in the fog. Theo picks the easiest-looking ground, which drifts a little to the right (west) of the bearing. Maya, counting paces and watching her footing, follows. At about 6,200 ft they drop into a gully with a dry creekbed and everyone relaxes: "There's the draw." They follow it down for 20 minutes without checking the compass. It's a classic §2 chain: small drift, a feature that *seems* to match, and then no more checks.

#### Noticing

At 1:10 p.m., about 820 paces (about 1.1 km) from the saddle, Maya checks the compass out of habit, and the **direction of the gully** is wrong: it descends toward about **206° magnetic**, not 154°. That's a 52° difference, far too much for a wiggle in the draw. Other clues line up:

- The slope across the gully falls away to the **southwest**, not the south-southeast.
- The altimeter reads **5,850 ft**. In the Saddle Draw, they'd be close to the trail by now and hearing Larch Creek; here, there's no sound of water.
- The gully is getting steeper and narrower.

> [!IMPORTANT]
> **The moment you notice a mismatch, stop.** Don't "just go a bit farther to see." Maya calls a halt and says so plainly: "I think we're in the other draw. Let's figure it out before we take another step."

#### Relocating

They run the **STOP** procedure from §38:

- **Stop:** they sit down. Alex hands out snacks. Nobody's hurt, it's 1:10 p.m. with six hours of daylight, and they're 2 km from a trail.
- **Think:** last known position: the saddle, about 820 paces (about 1.1 km downhill) ago. They've been descending a draw that runs southwest. On the map, the only draw below the saddle that runs southwest is **the wrong draw**, heading toward the cliffs above Larch Creek.
- **Observe:** elevation 5,850 ft, in a southwest-trending draw, slope facing southwest. On the map, the wrong draw reaches 5,850 ft at about **498620 E, 5082850 N** (point W on Figure 12). The cliffs are about 400 m farther down the draw. Maya's phone, checked now, shows the blue dot right at that spot. Three methods agree.
- **Plan:** two options.

| Option | Bearing / distance | Climb | Pros | Cons |
|---|---|---|---|---|
| A. Back to the saddle, then down the right draw | 023° magnetic, 1.14 km, then the R2 leg | +624 ft, then the full descent | Returns to a certain point | Long; tiring; repeats the tricky spot |
| B. Traverse southeast to the junction | 131° grid = **120° magnetic**, 1.57 km | +30 ft, then −400 ft | Shorter; gently downhill; heads away from the cliffs | Crosses a spur and the Saddle Draw in fog |

Maya picks **B**, because it has a huge **catching feature**: the Larch Creek trail runs across the bottom of the slope, and they can't miss it heading southeast. Better still, the bearing doesn't need to be perfect: any point where they hit the trail is fine, because they're going east to the car anyway. If they hit the trail west of the junction, they'll come to the junction; if they hit it east of the junction, they're already past it. Either way: **turn left on the trail.** The cliffs are behind them to the southwest, and the traverse moves away from them.

> **Try It Yourself (15 mins):** (a) Check the bearing for option B: from W (498620, 5082850) to J (499800, 5081810). Convert it to magnetic. (b) For option A, what's the magnetic bearing from W back to the saddle (499250, 5083800)? (c) Name two things the group could have done to avoid the mistake in the first place. (Answers in Appendix D.)

---

### 35. Getting Back: Catching Features and the Debrief

#### The traverse

They set 120° magnetic and leapfrog, with Maya keeping the count. For the first 300 m they climb gently over the **spur** between the two draws: a collecting feature that confirms they're moving the right way. Then the ground drops into a broader draw with a **dry creekbed running south-southeast**: the Saddle Draw, right where it should be. *Check.* Now it's an easy handrail: they follow it downhill (on the correct side this time), and at 1:55 p.m. they step onto the Larch Creek trail at a post with no sign: **the junction**. Altimeter 5,480 ft. *Check.*

From there it's an easy 50-minute walk east along the trail with the creek on their right. They reach the car at 2:50 p.m., five minutes later than planned, with the fog lifting off the ridge behind them. Maya texts her mom: "Back at the car, all good."

#### The debrief

On the drive home, they talk through the day. Debriefs are where you actually get better, so make them a habit, even after trips that went perfectly.

| What happened | What went well | What to do differently |
|---|---|---|
| Junction confirmed with four independent clues | Didn't leave the trail at the wrong place | Keep doing it |
| Fog at the saddle | Met it at a known point; leg had a catching feature; aimed off | Keep doing it |
| Wrong draw on the return | Noticed within about 1 km; stopped; relocated with three methods; chose a route with a big catching feature | Check the compass every 100 to 200 m below the saddle where the draws split; navigator leads in poor visibility; predict the "wrong draw" clues before leaving the saddle |
| Times | Close to the adjusted Naismith estimate | Add a navigation-delay buffer in fog |

Notice that the mistake was **small and caught early**, and that the fix was calm and systematic. That's what pro enough looks like. Nobody navigates perfectly. Good navigators keep mistakes small.

```mermaid
flowchart LR
    A["Plan at home"] --> B["Leg 1: trail handrail"]
    B --> C["Leg 2: draw to saddle"]
    C --> D["Leg 3: aim off in fog"]
    D --> E["Return: wrong draw"]
    E --> F["STOP and relocate"]
    F --> G["Traverse to catching feature"]
    G --> H["Debrief"]
```

> **Try It Yourself (1–3 hours, with an adult if under 18):** Plan your own "Bluebell Lake" day on a real map of a park or forest near you, using the same table as §30: legs, bearings with current declination, distances, climb, pace counts, handrails, attack points, catching features and time. Then walk it (on trails or in open, permitted terrain) and hold your own debrief afterward. (No set answers; Appendix D has a checklist for grading yourself.)

---
## Part 6: Real-World Navigation, and When It Goes Wrong

### 36. Off-Trail Travel and Leave No Trace

Leaving the trail is where navigation gets fun, and also where your footprints matter most. Trails concentrate impact on purpose. Off-trail, a few careless groups can create a new "social trail" that erodes, braids across meadows, and lures the next hiker off course (which, as §2 showed, is how people get lost). Here's how to travel off-trail lightly and legally.

#### Know whether you're allowed

- **Check the rules.** Some areas restrict or prohibit off-trail travel (sensitive habitat, restoration areas, some national park zones, seasonal wildlife closures). Wilderness areas may limit group size. Private land needs the owner's permission. The land manager's website or ranger station will tell you.
- **Respect closures and signs**, even when the closed area looks like the obvious route.

#### The Seven Principles

The Leave No Trace Center for Outdoor Ethics organizes low-impact travel into seven principles: **Plan Ahead and Prepare; Travel and Camp on Durable Surfaces; Dispose of Waste Properly; Leave What You Find; Minimize Campfire Impacts; Respect Wildlife; and Be Considerate of Other Visitors.** For navigators, the first two matter most:

- **Planning ahead** is literally what this guide is about: a navigated route that avoids sensitive ground, stays on durable surfaces, and doesn't need rescuing.
- **Durable surfaces** are things that can take footsteps: rock, gravel, sand, dry grass, and snow deep enough to protect the plants underneath. Leave No Trace notes that even rock has its fragile parts (lichens scuff off), and that fragile soils, such as the dark, crusty living soils of deserts, can be wrecked by a single footstep.

#### How to walk off-trail

- **In undisturbed places, spread out** rather than walking in single file, so no single line gets trampled into a path. (Exception: on fragile living soils, Leave No Trace advises staying in a line on the most durable route you can find, or avoiding them entirely.)
- **Pick the durable route**: rock bands, gravel, dry grass, stream gravels, over wet meadows, moss and fragile vegetation.
- **Don't build cairns or flag routes** unless land managers do it; unofficial markers mislead others into terrain they didn't plan for.
- **Avoid wet, boggy ground and steep, loose slopes** where footsteps cause erosion; they're usually slower anyway.
- **Respect wildlife**: give animals space, especially in breeding seasons, and never feed them.

#### Safety off-trail

Off-trail travel is slower, harder and less forgiving: brush, deadfall, loose rock, cliffs that the map's contour interval hides, and creek crossings. Add time (§24), stay together, and choose routes with good handrails and catching features. *The Pro Enough Guide to Camping & Backpacking* covers Leave No Trace camping in detail, and *The Pro Enough Guide to First Aid* covers what to do if someone is hurt.

> **Try It Yourself (15 mins):** On the Larch Creek map (Figure 11), suppose the land manager has closed the meadows around Bluebell Lake's shoreline for restoration. How would you change the route on Leg 3 and at the lake? Then look up whether off-trail travel is allowed in a park or forest near you, and what the group-size limit is.

---

### 37. Orienteering: The Best Practice Field There Is

The fastest way to get good at navigation is to do a lot of it, with immediate feedback, on terrain where getting lost is safe. That's exactly what **orienteering** is.

#### What it is

Orienteering is a sport where you navigate with a detailed map (and usually a compass) between a series of **control points** marked on the map, in order, as fast as you can. In the terrain, each control is marked with an orange-and-white flag, and you record your visit with a punch or an electronic chip. The maps are special: usually 1:10,000 or 1:15,000, with contour intervals of a few meters and symbols for things like boulders, pits, vegetation density and how easy the forest is to run through.

#### Why it's perfect practice

- **Every leg is a navigation problem** with an instant answer: either the flag is there or it isn't.
- **Courses come in difficulty levels.** In the US, clubs commonly use color-coded courses: **White** (beginner, mostly on trails), **Yellow** (advanced beginner), **Orange** (intermediate) and harder courses beyond. Start at White or Yellow regardless of your fitness; you're there to learn.
- **It teaches exactly the techniques in Part 4**: handrails, attack points, aiming off, catching features and terrain association. Orienteers just call them by the same names and use them at a run.
- **It's friendly.** Most meets welcome walkers, families and groups; you'll see people of every age and fitness level. Many clubs offer beginner clinics on the day.
- **Permanent courses**: many parks have permanent orienteering courses with fixed markers and downloadable maps you can do any time.

#### Getting started

Find a club through **Orienteering USA** (orienteeringusa.org), the national governing body in the US; other countries have their own federations (British Orienteering, Orienteering Canada and so on, all listed through the International Orienteering Federation). Show up to a local meet, ask for the beginner course, and ask someone to explain the map legend. There are also longer-format variants such as **rogaining** (team navigation over many hours with points for each control) once you get hooked.

> [!TIP]
> **Map-reading beats running.** In orienteering, the fastest runner rarely wins. The winner is the person who makes the fewest mistakes. That's true on a hiking trip too.

> **Try It Yourself (one event):** Find the nearest orienteering club or permanent course and complete a beginner course. Afterward, draw the route you actually walked on the map and compare it with the straight lines between controls. Where did you lose time? Which technique from Part 4 would have helped?

---

### 38. "I'm Lost": A Calm Relocation Procedure

Every navigator, sooner or later, looks up from the map and realizes they don't know where they are. That moment isn't a failure. It's a normal part of moving through wild places, and what you do in the next ten minutes matters far more than how you got there.

#### First: is anyone in danger?

If anyone is **injured, seriously ill, hypothermic, or in immediate danger**, or if darkness, weather or exhaustion make moving unsafe, the priority is help, not navigation:

- **Call 911** if you have any signal (112 in the EU, 999 in the UK). Even a weak signal may get a call or a text through; in many US areas you can also text 911, but a call is better where possible. Give your location as coordinates from your phone (§11), say the format, and describe the terrain and your group.
- **No cell service?** Use satellite SOS on a phone that has it, a satellite messenger, or a PLB (§3).
- **Stay put**, make yourselves visible and audible (bright clothing, whistle: three blasts, pause, repeat), and conserve warmth and water. Searchers find people who stay in one place much more easily than people who keep moving. *The Pro Enough Guide to Wilderness Survival* covers shelter, warmth and signaling, and *The Pro Enough Guide to First Aid* covers injuries.

If nobody is in danger and you have daylight, work the problem.

#### S.T.O.P.

The U.S. Forest Service, many state agencies and outdoor organizations teach the same four steps:

1. **Stop.** As soon as you suspect you're lost, stop moving. Sit down, eat something, drink something. Panic is the real danger; walking fast in a random direction is how a small problem becomes a big one.
2. **Think.** Where were you last sure of your position? What have you done since (direction, time, distance, terrain)? What should you be able to see if you were where you thought?
3. **Observe.** Look around and collect facts: slope direction (aspect, from your compass), landforms (on a spur? in a draw?), streams and which way they flow, elevation (altimeter), anything you can see in the distance, sun direction, and your phone's position if it has one.
4. **Plan.** Decide on one deliberate action, and only move with a reason. The Forest Service's advice is clear: if you're not confident of your route, or it's getting dark, or you're injured or near exhaustion, **stay where you are.**

```mermaid
flowchart TD
    A["Not sure where you are"] --> B{"Anyone hurt, in danger, or out of daylight?"}
    B -->|"Yes"| C["Call 911 or SOS; stay put; signal"]
    B -->|"No"| D["STOP: sit, eat, think"]
    D --> E["Last known point, direction, time since"]
    E --> F["Observe: aspect, landform, water, elevation, phone"]
    F --> G{"Position found?"}
    G -->|"Yes"| H["Re-plan the route from here"]
    G -->|"No"| I{"Known safe catching feature nearby?"}
    I -->|"Yes"| J["Bearing to it, aiming off; walk carefully"]
    I -->|"No"| K["Retrace to last known point, or stay put and call for help"]
```

#### Relocation tools, from easiest to hardest

1. **Check the phone or GPS.** If it has a position fix and an offline map, this usually solves it in seconds. Then confirm with terrain (§22).
2. **Retrace your steps** to the last place you were sure of, if you can follow your own route back confidently. A recorded GPS track makes this easy.
3. **Use terrain and elevation.** Combine aspect, landform and altimeter reading: "a southwest-facing slope in a draw at 5,850 ft" may match only one place on the map, exactly as in §34.
4. **Resection (two bearings).** If you can see and identify two or more landmarks, take a bearing to each, convert to map bearings, and draw the **back bearings** from the landmarks on the map. You're where the lines cross. Landmarks about 60° to 120° apart give the clearest crossing; a third bearing makes a small triangle (a "cocked hat") that shows how precise you were.

![Two landmarks, Peak A to the northwest and Tower B to the northeast. A blue line runs from Peak A at a back bearing of 151 degrees and a green line from Tower B at 224 degrees; they cross at a red circle labeled "you are here"](figures/fig09_resection.svg)

*Figure 13. Resection. Measure bearings to two known features, draw the back bearings from them on the map, and read your position where the lines cross.*

5. **Head for a catching feature.** If you know roughly where you are and there's a big, safe linear feature (a road, a trail, a large river, a lakeshore) that you *can't miss* in some direction, take a bearing toward it, aim off so you'll know which way to turn when you reach it, and walk carefully. This is what Maya did in §34.

#### What not to do

- **Don't keep walking "to see what's over the next rise."** Each step without a plan moves you farther from your last known point and from where searchers will look.
- **Don't split up** to look for the trail.
- **Don't follow a drainage downhill hoping it leads out**, except as a last resort with daylight: the Forest Service calls this difficult and possibly dangerous, and drainages often end in cliffs, waterfalls and thick brush.
- **Don't ignore the clock.** Decide early to stop for the night in a good spot rather than late in a bad one.

#### Kids

Teach children the simple version, from the **Hug-a-Tree** program that search-and-rescue teams have taught for decades: if you're lost, **stay put** (hug a tree), make noise with a whistle (three blasts, pause, repeat), and don't hide from searchers; people looking for you aren't angry. Give every child a whistle and practice it.

> **Try It Yourself (20 mins):** (a) Practice resection: from a spot in a park where you can see two identifiable landmarks on a map, take bearings to both, plot the back bearings, and compare your result with your phone's position. (b) In Figure 13, you measure 331° to Peak A and 44° to Tower B. What back bearings do you draw from each? (c) Write your own one-card "I'm lost" procedure, in your own words, and put it in your map bag. (Answers in Appendix D.)

---
## Appendix A: The "Pro Enough" Land Navigation Cheat Sheet

*Print this page, trim it, and keep it in your map bag.*

### Before You Go

| Do this | How | Note |
|---|---|---|
| Get the map | USGS TopoView (free US Topo GeoPDF), agency map, commercial trail map | Print at 100%; zip bag |
| Read the margin | Date, scale, contour interval and units, datum, declination year | Interval and units every time |
| Get current declination | NOAA NCEI magnetic field calculator | Write it big on the map |
| Plan legs | Bearing, distance, climb, handrail, attack point, catching feature | Write bearings on the map |
| Estimate time | Naismith: 1 h per 5 km + 1 h per 600 m climb | Add for off-trail, groups, breaks |
| Set turnaround time | From sunset and return time | Leave an hour of buffer |
| Download offline maps | Topo layer, generous margin | Test in airplane mode |
| Leave a trip plan | Route, people, car, return time, "call for help if" time | With someone not going |

### Compass Moves

| Job | Steps |
|---|---|
| Follow a bearing | Set bearing at index line → hold level, arrow forward → turn body until red is in the shed → sight a target → walk to it → repeat |
| Take a bearing to something you see | Point arrow at it → turn bezel until red is in the shed → read at index (magnetic) |
| Bearing from the map | Edge on the line, arrow toward destination → turn bezel so orienting lines match map north lines (N up) → read (map bearing) → correct for declination |
| Plot a bearing on the map | Convert to map bearing → edge through the known point → turn whole compass until orienting lines match map north → draw the line |
| Orient the map | Bezel at N → edge along a north line → turn map until needle points at declination (or red in the shed if adjustable) |
| Back bearing | Add 180° if under 180°, else subtract 180° |

### Declination

| Rule | Example (11° E) | Example (13° W) |
|---|---|---|
| Magnetic = map − declination (east +, west −) | Map 060° → compass 049° | Map 060° → compass 073° |
| Map = magnetic + declination | Compass 200° → map 211° | Compass 200° → map 187° |
| Memory aid, map to compass | "East is least" (subtract) | "West is best" (add) |

### Map Reading

| Clue | Meaning |
|---|---|
| Lines close together / far apart | Steep / gentle |
| V's pointing toward higher numbers | Draw or valley (water runs down the middle) |
| V's or U's pointing toward lower numbers | Spur or ridge |
| Hourglass between two highs | Saddle |
| Closed rings / rings with inward ticks | Hill / depression |
| Slope % | rise ÷ run × 100; 100% = 45° |
| Index contour | Every 5th line, labeled |

### Scale and Distance

| Scale | 1 cm = | 1 km = |
|---|---|---|
| 1:24,000 | 240 m | 4.17 cm |
| 1:25,000 | 250 m | 4 cm |
| 1:50,000 | 500 m | 2 cm |

### Coordinates

| Format | Example |
|---|---|
| Decimal degrees | 45.90777, −111.00967 |
| Degrees, minutes, seconds | 45°54′27.96″ N, 111°00′34.81″ W |
| Degrees, decimal minutes | 45°54.466′ N, 111°00.580′ W |
| UTM | 12T 499250 m E, 5083800 m N (read right, then up) |
| MGRS / USNG | 12T VR 99250 83800 |

### Techniques

| Technique | One-liner |
|---|---|
| Handrail | Follow a line feature along your route |
| Catching feature | A line across your route that says "too far" |
| Attack point | Big easy feature near a small target; short careful leg from it |
| Aiming off | Aim deliberately to one side of a target on a line, then turn the known way |
| Pace count | Double paces per 100 m; calibrate flat, up, down, brush |
| 1-in-60 | 1° error ≈ 17 m off per km |
| Leapfrog | Partner ahead on the bearing in fog or dark |

### "I'm Lost" Card

| Step | Action |
|---|---|
| 0 | Anyone hurt, in danger, out of daylight? **Call 911 / SOS, stay put, signal** (whistle: 3 blasts, pause, repeat) |
| S | **Stop.** Sit, eat, drink |
| T | **Think.** Last known point; direction, time, distance since |
| O | **Observe.** Aspect, landform, water flow, elevation, landmarks, phone |
| P | **Plan.** Retrace, resect, or bearing to a big catching feature; if unsure, **stay put** |

### Numbers Worth Memorizing

| Number | What it is |
|---|---|
| 911 (US), 112 (EU), 999 (UK) | Emergency |
| 3 whistle blasts | Signal for help |
| 1° latitude ≈ 111 km; 1′ ≈ 1.85 km | Coordinate sanity checks |
| 1° error ≈ 17 m per km | 1-in-60 rule |
| 5 km/h + 600 m/h | Naismith's rule |
| About 8 m per hPa | Barometric altimeter, near sea level |
| Polaris: about 5× the pointer gap | Within about 1° of true north |

---

## Appendix B: The "Pro Enough" Glossary

### A
- **Agonic line:** the line on Earth's surface where magnetic declination is zero; in the US it currently runs near 93° W.
- **Aiming off:** deliberately aiming to one side of a target on a linear feature so you know which way to turn when you reach the feature.
- **Altimeter:** an instrument that shows elevation, usually by measuring air pressure (barometric) or from satellites (GPS altitude).
- **Aspect:** the compass direction a slope faces (the direction downhill).
- **Attack point:** an easy-to-find feature near a hard-to-find target, used as the start of a short, careful final leg.
- **Avalanche terrain:** snow-covered slopes steep enough to slide (most avalanches start on slopes of about 30° to 45°) and the areas below them.
- **Avenza Maps:** a phone app that displays georeferenced PDF maps (such as USGS GeoPDFs) and shows your position on them.
- **Azimuth:** another word for bearing.

### B
- **Back bearing:** the reverse of a bearing, 180° from it; the direction back the way you came.
- **Barometric altimeter:** an altimeter that converts air pressure to elevation; drifts with weather and needs calibration.
- **Baseplate compass:** a liquid-filled magnetic compass mounted in a rotating bezel on a clear rectangular plate; the standard compass for map work.
- **Bearing:** a direction expressed as an angle clockwise from north, 0° to 360°.
- **BeiDou:** China's global satellite navigation system.
- **Benchmark (BM):** a permanent survey marker with a known position and elevation, often shown on topo maps.
- **Bezel (housing):** the rotating dial of a compass, marked in degrees.
- **Big Dipper:** a bright pattern of seven stars in Ursa Major whose front "pointer stars" lead to Polaris.
- **Box detour:** going around an obstacle with three right-angle turns and counted paces, then resuming the original line.

### C
- **CalTopo:** a mapping and route-planning website and app with topographic layers and offline maps.
- **Catching feature (backstop):** a linear feature across your route just beyond your target that tells you you've gone too far.
- **Check feature:** a feature you plan to see at a decision point to confirm your position.
- **Cliff:** a vertical or near-vertical slope; contour lines merge, often with a cliff symbol.
- **Clinometer:** a scale for measuring slope angle, built into some compasses.
- **Cocked hat:** the small triangle formed when three resection lines don't meet at exactly one point; its size shows your error.
- **Collar (margin):** the border area of a map with its title, scale, legend, datum and declination diagram.
- **Collecting feature:** a feature you pass along the way that confirms you're on track.
- **Concave slope:** a slope that is gentle at the bottom and steepens toward the top (contours spread out low, crowded high).
- **Contour interval:** the vertical distance between adjacent contour lines, printed in the map margin.
- **Contour line:** a line on a map joining points of equal elevation.
- **Control (orienteering):** a checkpoint marked on the map and by an orange-and-white flag on the ground.
- **Convex slope:** a slope that is gentle at the top and steepens toward the bottom (contours spread out high, crowded low).
- **Cairn:** a pile of stones used as a route marker; don't build unofficial ones.
- **Cut and fill:** places where a road or railroad was dug through high ground (cut) or built up across low ground (fill).

### D
- **Datum:** the model of the Earth's shape that coordinates are referenced to (for example WGS 84, NAD83, NAD27).
- **DD (decimal degrees):** latitude and longitude written as decimal numbers, such as 45.90777.
- **DDM (degrees and decimal minutes):** a format such as 45°54.466′ N.
- **Dead reckoning:** estimating position from a known starting point, direction and distance traveled.
- **Declination (magnetic declination, variation):** the angle between true north and magnetic north at a place and time; east or west.
- **Declination diagram:** a small diagram in a map margin showing true, grid and magnetic north and the year of the declination value.
- **Depression:** a closed low area with no outlet; shown by contours with inward-pointing ticks.
- **Direction-of-travel arrow:** the arrow on a compass baseplate that points where you are going.
- **DMS (degrees, minutes, seconds):** a format such as 45°54′27.96″ N.
- **Double pace:** two steps (counting each time one foot, usually the left, touches down); the unit of a pace count.
- **Draw:** a small valley cut into a slope; contours form V's pointing uphill.
- **Durable surface:** ground that withstands foot traffic with little damage: rock, gravel, sand, dry grass, deep snow.

### E
- **Easting:** the east–west coordinate in a grid system such as UTM, in meters.
- **Equation of time:** the seasonal difference (up to about 16 minutes) between solar time and clock time.
- **Equinox:** the two dates each year (around March 20 and September 22) when the sun rises due east and sets due west.

### G
- **Galileo:** the European Union's global satellite navigation system.
- **Gaia GPS:** a topographic mapping and navigation app with offline maps.
- **GeoPDF:** a PDF map with embedded coordinate information, used for USGS US Topo maps.
- **Geocaching:** a game of finding hidden containers using GPS coordinates; good coordinate practice.
- **GLONASS:** Russia's global satellite navigation system.
- **GNSS (Global Navigation Satellite System):** the general term for satellite positioning systems (GPS, Galileo, GLONASS, BeiDou).
- **GPS (Global Positioning System):** the US satellite navigation system; also used loosely for any satellite positioning device.
- **Grid north (GN):** the direction of the vertical grid lines on a map; close to true north on most US topos.
- **Grid–magnetic angle:** the angle between grid north and magnetic north, used in place of declination when measuring bearings from the grid.
- **Grid reference:** a position read from a map grid, such as "992 838" (six figures, 100 m precision).

### H
- **Handrail:** a linear feature running along your route that you can follow.
- **Hill:** high ground sloping down in all directions; closed contour rings.
- **hPa (hectopascal):** a unit of air pressure equal to one millibar.
- **Hug-a-Tree:** a long-running program that teaches children to stay put and signal when lost.

### I
- **Index contour:** a heavier, labeled contour line, usually every fifth line.
- **Index line:** the mark on a compass where the bearing is read from the bezel.
- **Intermediate contour:** a lighter contour line between index contours.
- **Intermittent stream:** a stream that flows only part of the year; shown with dashes or dots.
- **International Orienteering Federation (IOF):** the world governing body for orienteering.
- **Intervisibility:** whether two points can see each other over the terrain between them.

### L
- **Large-scale map:** a map showing a small area in great detail (for example 1:10,000).
- **Latitude:** angular distance north or south of the equator, 0° to 90°.
- **Latitude band:** the letter in a UTM zone designation (such as the T in 12T), marking an 8° band of latitude.
- **Leapfrogging:** sending a partner ahead on a bearing, steering them onto the line, then walking to them; used in fog and darkness.
- **Living soil (biological soil crust):** fragile, crusty soil communities, especially in deserts, that a single footstep can damage.
- **Leave No Trace (LNT):** a set of seven principles for minimizing impact outdoors, maintained by the Leave No Trace Center for Outdoor Ethics.
- **Legend (key):** the part of a map that explains its symbols.
- **Lensatic compass:** a military-style compass with a sighting wire and lens, typically used without a baseplate.
- **Longitude:** angular distance east or west of the prime meridian, 0° to 180°.

### M
- **Magnetic north (MN):** the direction a compass needle points at a given place.
- **Magnetometer:** an electronic sensor that measures magnetic fields; the basis of phone compasses.
- **MGRS (Military Grid Reference System):** a UTM-based grid system using 100-km square letters, such as 12T VR 99250 83800.
- **Mils:** an angular unit used on military compasses; the US military uses 6,400 mils in a circle.

### N
- **NAD27, NAD83:** North American Datums of 1927 and 1983; positions can differ by tens of meters (or more in UTM) between them.
- **Naismith's rule:** a time estimate of 1 hour per 5 km (3 miles) plus 1 hour per 600 m (2,000 ft) of ascent.
- **NCEI (National Centers for Environmental Information):** the NOAA office that publishes the World Magnetic Model and online declination calculators.
- **NOAA (National Oceanic and Atmospheric Administration):** the US agency responsible for weather, magnetic field models and beacon registration.
- **Northing:** the north–south coordinate in a grid system such as UTM, in meters.
- **NPS (National Park Service):** the US agency that manages national parks.
- **NWCG (National Wildfire Coordinating Group):** the body that sets training standards for US wildland firefighters, including map and compass material.

### O
- **Offline map:** map data downloaded to a device so it displays without a network connection.
- **One-in-sixty (1-in-60) rule:** a rule of thumb that a 1° bearing error puts you off line by about 1 unit for every 60 units traveled (roughly 17 m per km).
- **Orienteering:** a sport of navigating between control points with a map and compass.
- **Orienteering USA:** the national governing body for orienteering in the US; its site lists local clubs.
- **Orienting arrow:** the arrow in the floor of the compass housing that turns with the bezel.
- **Orienting lines:** parallel lines in the compass housing, aligned with the map's north–south lines when measuring bearings.
- **Orienting the map:** turning the map so its north points to true north on the ground.

### P
- **Pace beads (ranger beads):** a cord of sliding beads for tallying distance by pace count.
- **Pace count:** the number of double paces you take to cover 100 meters.
- **Perennial stream:** a stream that flows all year; a solid blue line.
- **PLB (personal locator beacon):** a 406 MHz distress beacon that alerts search and rescue by satellite; must be registered with NOAA in the US.
- **Polaris (North Star):** the star within about 0.7° of the north celestial pole.
- **Profile:** a side view of elevation along a line across a map.

### Q
- **Quadrangle (quad):** a USGS map covering a fixed area of latitude and longitude, such as 7.5 minutes by 7.5 minutes.

### R
- **Red in the shed:** the reminder to align the red end of the needle inside the orienting arrow.
- **Relocation:** working out your position after becoming unsure of it.
- **Resection:** finding your position by drawing back bearings from two or more known landmarks.
- **Reverse polarity:** a compass needle remagnetized by a strong magnet so that it points south.
- **Ridge:** a long line of high ground sloping down on both sides.
- **Rogaining:** a long-format team navigation sport scoring points for controls visited.
- **Romer:** a small scale for reading grid references precisely, matched to the map scale.
- **Rule of V's:** where contours cross a stream, they form V's that point upstream.

### S
- **Saddle (col, pass):** a low point on a ridge between two higher points.
- **SAR (search and rescue):** the organizations and volunteers who find and help lost or injured people; in most of the US, coordinated by the county sheriff.
- **Satellite messenger:** a device that sends and receives text messages and SOS alerts by commercial satellite; requires a subscription.
- **Scale:** the ratio between distance on a map and on the ground.
- **Selective Availability:** the deliberate degradation of civilian GPS accuracy, switched off in May 2000.
- **Shadow-stick method:** marking a stick's shadow tip twice to find an approximate east–west line.
- **Slope:** steepness, as rise over run (percent) or as an angle (degrees).
- **Silva and Suunto:** two long-established compass makers mentioned in this guide; Silva's founders helped develop the liquid-filled baseplate compass in 1930s Sweden.
- **Small-scale map:** a map showing a large area with less detail (for example 1:250,000).
- **Solar noon:** the moment the sun is highest; due south for observers north of the Tropic of Cancer.
- **Social trail:** an unofficial path worn by people walking off-trail.
- **Southern Cross:** a southern-hemisphere constellation used to estimate the direction of south.
- **Spot elevation:** a single marked elevation on a map, often on a summit or pass.
- **Spur:** a short finger of high ground descending from a hill or ridge; contours point downhill.
- **STOP (Stop, Think, Observe, Plan):** the widely taught first response to being lost.
- **Supplementary contour:** a dashed contour at a fraction of the interval, used in flat areas.

### T
- **Ten Essentials:** a standard list of items to carry on every hike; navigation (map, compass, GPS) is one of them.
- **Terrain association:** navigating by matching landforms you see to the contours on the map.
- **Thumbing the map:** keeping your thumb on your current position on a folded map as you move.
- **Topographic map (topo):** a map that shows land shape with contour lines along with water, vegetation and human features.
- **The National Map:** the USGS online portal for downloading US Topo maps and map data.
- **TopoView:** the USGS website for viewing and downloading current and historical topographic maps.
- **Track:** a recorded line of positions from a GPS or phone.
- **Triangulation:** surveying by measuring the angles of a chain of triangles.
- **True north (TN):** the direction to the geographic North Pole.
- **Turnaround time:** a preset time at which you turn back regardless of progress.

### U
- **US Topo:** the current series of USGS 7.5-minute, 1:24,000 digital topographic maps (2009 onward).
- **USGS Store:** the USGS website for buying printed topographic maps.
- **USGS (U.S. Geological Survey):** the US agency that produces national topographic maps.
- **USNG (US National Grid):** a UTM-based grid in the same format as MGRS, used by many US emergency responders.
- **UTM (Universal Transverse Mercator):** a worldwide grid of 60 zones giving positions as eastings and northings in meters.

### V
- **Valley:** a long low area between higher ground, usually with a stream; contours point upstream.
- **Variation:** the nautical and aviation term for magnetic declination.

### W
- **Waypoint:** a saved position in a GPS or app.
- **WGS 84 (World Geodetic System 1984):** the datum used by GPS.
- **Whiteout:** conditions in snow and cloud where the horizon and terrain become invisible.
- **WMM (World Magnetic Model):** the NOAA and British Geological Survey model of Earth's magnetic field used for declination; WMM2025 is valid until late 2029.

### Z
- **Zone (UTM):** one of 60 north–south strips, each 6° of longitude wide, in the UTM system.

---

## Appendix C: Where to Learn More

### Books

- ***Be Expert with Map and Compass*** by Björn Kjellström (later editions updated by Carina Kjellström Elgin): the classic baseplate-compass and orienteering primer from one of the compass's co-developers.
- ***Wilderness Navigation*** by Bob Burns and Mike Burns (Mountaineers Books): a clear, practical guide to map, compass, altimeter and GPS for hikers and climbers.
- ***Mountaineering: The Freedom of the Hills*** (The Mountaineers): the standard mountaineering textbook, with solid navigation chapters and the modern Ten Essentials.
- ***The Natural Navigator*** by Tristan Gooley: an engaging, honest look at navigating by sun, stars, plants and weather, including what doesn't work.
- ***Lost Person Behavior*** by Robert J. Koester (dbS Productions): the search-and-rescue reference on how and where lost people are found; fascinating reading on why people get lost.

### Official sources

- **USGS TopoView and The National Map:** free current and historical topographic maps; the USGS US Topo map symbol guide explains every symbol.
- **NOAA NCEI magnetic field calculators:** current declination for any location and date from the World Magnetic Model.
- **NOAA SARSAT beacon registration** (beaconregistration.noaa.gov): free, required registration for 406 MHz PLBs in the US.
- **US Army TC 3-25.26, *Map Reading and Land Navigation*:** a thorough, free public training manual; heavy on military methods, but excellent on terrain features and grid references.
- **National Park Service, Ten Essentials** and **U.S. Forest Service, "If You Get Lost"** pages: short, authoritative safety guidance.
- **Leave No Trace Center for Outdoor Ethics** (lnt.org): the Seven Principles and guidance on off-trail travel.

### Apps and tools

- **CalTopo** and **Gaia GPS:** route planning, topo layers, offline maps, printing.
- **Avenza Maps:** for USGS GeoPDFs and official agency maps on your phone.
- Your phone's own emergency satellite features (where available): learn and test the demo before you need it.

### Courses, clubs and practice

- **Orienteering USA** (orienteeringusa.org) and local clubs; **International Orienteering Federation** for other countries. The best hands-on practice there is.
- **NOLS** (wilderness skills courses, including navigation) and **SOLO** and **Wilderness Medical Associates** (wilderness first aid, which pairs well with navigation).
- **REI** and other outdoor retailers often run introductory map-and-compass classes.
- **Outing clubs** such as The Mountaineers, the Appalachian Mountain Club and Sierra Club chapters run navigation courses and trips.
- **Scouting America** and **Girl Scouts of the USA**: navigation is a core part of their outdoor programs.
- **Local search-and-rescue teams** often train volunteers and run public safety talks (including Hug-a-Tree for kids).
- **Geocaching:** a free treasure-hunt game using GPS coordinates; good practice reading and entering coordinates.

### Other Pro Enough guides

- *The Pro Enough Guide to Wilderness Survival* (staying put, shelter, signaling)
- *The Pro Enough Guide to Camping & Backpacking* (trip planning, Leave No Trace camping)
- *The Pro Enough Guide to First Aid* and *The Pro Enough Guide to Emergency Preparedness*
- *The Pro Enough Guide to Ham Radio & Emergency Communications* (radios, beacons, satellite messengers)
- *The Pro Enough Guide to Trigonometry* (bearings, atan2, triangulation) and *The Pro Enough Guide to Astronomy & Astrophotography* (the night sky)

---

## Appendix D: Answers to the Try It Yourself Problems

Open-ended exercises are marked "open"; there's no single right answer, but the notes say what to look for.

- **1–5.** Open. For §3, the compass should settle within a few seconds and point the same way each time; the offline map should show contours in airplane mode.
- **6.** (a) 7.5 × 240 m = 1,800 m, about 1.12 miles. (b) 3.5 km ÷ 0.5 km per cm = 7 cm. (c) At 80%, 5 cm on the printout is 6.25 cm on the true-scale map: 6.25 × 240 m = 1,500 m. (Or just use the scale bar.)
- **7.** Open.
- **8.** (a) East: elevations fall toward the trailhead, and the contour V's on the creek point west (upstream). (b) 200 ft (five 40-ft intervals). (c) Eight index contours: 5,600 through 7,000 ft (the junction is at about 5,480 ft, Point 7101 at 7,101 ft).
- **9.** (a) The saddle is at about 499250 E, 5083800 N, labeled "saddle." (b) The draw with the dashed creeklet running from the saddle area south-southeast to the junction. (c) The draw heading southwest from just below the saddle toward the cliffs (point W lies in it). (d) A basin: a bowl of low ground on the north side of the ridge, with an outlet stream draining it to the east.
- **10.** (a) 1 mm at 1:24,000 is 24 m (78.7 ft); 40 ÷ 78.7 ≈ 0.51, so about 51%, or arctan(0.51) ≈ 27°. (b) Rise 990 ft = 302 m over 2,070 m: about 14.6%. (c) Open.
- **11.** (a) 44°16′14.3″ N; 44°16.238′ N. (b) 121 + 45/60 + 36/3600 = 121.76, so −121.76.
- **12.** (a) About 499800 E, 5081800 N. (b) 005 838 (Point 7101 is at 500550 E, 5083800 N). (c) Elk Knob. (d) $\sqrt{10^2 + 780^2} \approx 780$ m.
- **13.** Open.
- **14.** (a) 215°, 360° (000°), 091°, 179°. (b) $\Delta E = 400\sin 120^\circ \approx 346$ m east; $\Delta N = 400\cos 120^\circ = -200$, so 200 m south. (c) $\Delta E = -1100$, $\Delta N = -120$: bearing $\operatorname{atan2}(-1100, -120) \approx 263.8^\circ$ grid, distance about 1,107 m.
- **15.** Open. Terrain and compass orientation usually agree within 5° to 10° for a beginner.
- **16.** Open. Within about 5 to 10 m of the start after 150 paces is very good; most first attempts miss by more.
- **17.** Open.
- **18.** (a) 333.6° (334°), 348°, 354° (005 − 11 = −6, add 360). (b) 211°. (c) 104°. (d) 336°. (e) $1500 \tan 4^\circ \approx 105$ m.
- **19.** Open. Many phones move the needle noticeably within about 10 to 20 cm.
- **20.** Example: 64, 65 and 63 double paces on three flat runs average 64 per 100 m.
- **21.** (a) $2070\tan 3.5^\circ \approx 127$ m; with 1°, about 36 m. (b) 650 × 0.78 ≈ 507 double paces.
- **22.** Sample: "The slope faces south-southeast. I'm in a shallow draw with a dry creekbed, a low spur on my left and the long slope of Point 7101 on my right. I'll cross about 25 contour lines (about 1,000 ft), with the steepest part in the middle; the draw fades about 300 m below the saddle; at the saddle the ground rises on both sides and falls ahead. In the wrong draw, the slope would face southwest, the draw would run toward 206° magnetic, and I'd be heading toward cliffs above the creek."
- **23.** Open.
- **24.** (a) 12/5 + 800/600 = 2.4 + 1.33 ≈ 3.7 h (about 3 h 45 min). (b) 7/3 + 2500/2000 = 2.33 + 1.25 ≈ 3.6 h (about 3 h 35 min). (c) Moving time 3.73 ÷ (2/3) ≈ 5.6 h; rest 10 min per moving hour ≈ 56 min; lunch 30 min; total ≈ 7.0 h, so you finish about 4:00 p.m.
- **25–27.** Open. For §26, a day of weather can easily move a barometric altimeter by 20 to 50 m.
- **28.** Open. (a) Expect the shadow line to be off by 5° to 20°. (c) Polaris's altitude should be within a few degrees of your latitude using the fist method (fists vary).
- **29.** (a) The saddle is about 630 ft lower than Point 7101, it has a draw leading straight up to it (a handrail), and it's unmistakable on arrival. (b) The lake itself, or the flat floor of the basin (the slope stops falling). (c) Back down the same draw to the Larch Creek trail; the trail runs across the whole south slope, so heading roughly south from anywhere on the ridge's south side reaches it (avoiding the cliffs to the west).
- **30.** (a) $\operatorname{atan2}(10, -780) \approx 179.3^\circ$ grid, 780 m. (b) 9.3 − 11 = −1.7, so 358.3°, about 358° magnetic. (c) 344.6 − 14.5 = 330.1°, about 330° magnetic; your true heading would be 341° instead of 344.6°, putting you about 127 m west (left) of the saddle after 2.07 km. (d) 3.59/3 + 1355/2000 ≈ 1.20 + 0.68 = 1.87 h, about 1 h 52 min, matching the metric estimate.
- **31.** (a) 328°. (b) A single bearing gives a line; where that line crosses a known linear feature (the trail) gives a point.
- **32.** (a) 1,680 ÷ 20.7 ≈ 81 double paces per 100 m. (b) At 81 per 100 m, 1,700 paces is about 2,090 m, only about 20 m past the saddle: the prediction was close.
- **33.** (a) $780 \tan 4^\circ \approx 55$ m west of the outlet, which is on the lake's east shore: fine here, but a 4° drift *east* would have put them on the stream with no idea which way to turn. (b) The stream must flow away from the lake (east). A stream flowing *toward* you, or the wrong way, would mean a different stream.
- **34.** (a) $\Delta E = 1180$, $\Delta N = -1040$: $\operatorname{atan2}(1180, -1040) \approx 131.4^\circ$ grid, 120° magnetic. (b) 33.6 − 11 ≈ 023° magnetic. (c) Any two of: check the compass every 100 to 200 m below the saddle where the draws split; have the navigator lead in fog; predict the wrong-draw clues before leaving the saddle; check the phone at the draw split; leapfrog on the bearing instead of following "easy ground."
- **35.** Self-check: Did your plan include current declination, a handrail, an attack point and a catching feature for each off-trail leg, a turnaround time, and a trip plan? Were your actual times within 25% of your estimate?
- **36.** Open. A good answer keeps to rock and gravel near the outlet, aims off onto the stream's gravel bars rather than the shoreline meadow, and eats lunch on rock.
- **37.** Open.
- **38.** (a) Open. (b) From Peak A: 331 − 180 = 151°. From Tower B: 44 + 180 = 224°. (c) Open.
