# Changelog

## 2026-12-28
Weekly guide: excluding Damascus, Berlin, Palermo and Vietnam are tied for
fewest published articles (7 each) now that last week's run brought Beirut
to 8. All three already have a–f on the type ladder and are only missing
g) day-trips-from-*. Re-checked `research/city-berlin.md`: still no day-trip
destination of any kind in the brief (no Potsdam, Sachsenhausen or any
excursion beyond the city), so day-trips-from-berlin stays ruled out —
writing it would mean inventing a destination from nothing. Between
Palermo and Vietnam: Vietnam's research (Marble Mountains, Ba Na Hills, My
Son Sanctuary, Cam Thanh) is already given full `do`-block treatment in
both `best-things-to-do-da-nang-hoi-an` and the 4-day itinerary, so a
dedicated day-trips guide would be near-total duplication of existing
pages. Palermo's day-trip material (Monreale, Cefalù, Segesta) only has
light compare-table mentions in its existing guides, plus Segesta has never
had its own write-up at all — continuing the network's rotation
(barcelona → beirut → berlin [ruled out] → palermo → vietnam), Palermo is
next up and genuinely supports a new, non-duplicative page.

Added `content/palermo-auto4.py` (`palermo-auto.py` through `-auto3.py`
were already taken) — **The Best Day Trips from Palermo: Monreale, Cefalù &
Segesta** (`/palermo/day-trips-from-palermo/`) — built only from facts in
`research/city-palermo.md` §B3 items 8 and 10: Monreale Cathedral (12th-century
Norman, ~6,500 m² Byzantine-style gold mosaics, ~8 km out), Cefalù (~70 km
east, Norman cathedral with its own Byzantine mosaics, beach, old town rated
among "Italy's most beautiful villages"), and Segesta (~100 km near Trapani,
near-perfectly preserved Doric temple and Greek theatre in open
countryside). No live bus/train fare or schedule was available in the brief
for Cefalù or Segesta, so the page says so explicitly rather than guessing
a number, and points to GetYourGuide or a rental car instead. The existing
Wikivoyage-sourced caution about Palermo's own city driving is repeated
from `best-things-to-do-in-palermo` rather than re-derived.

Ran `python3 build.py`: 47 articles (up from 46), one more city hub guide
count. This environment doesn't have the `BIZ_REPOS` local photo source
directory (same gap noted in the 2026-08-09 entry), so a full rebuild here
silently drops real business photos across every existing page that uses
them, replacing them with placeholder cards. To avoid shipping that
regression, only the new article's own output directory was kept from the
build; `docs/palermo/index.html` (guide count 8 → 9, plus a new "Go deeper"
card) and `docs/sitemap.xml` (new URL) were hand-patched to match what a
correct build would produce. Every other existing page in `docs/` is
untouched. Whoever runs `build.py` next from a machine with `BIZ_REPOS`
present should do a full rebuild to reconcile any drift.

PIN NEEDED: pin-palermo-daytrips.png -> /palermo/day-trips-from-palermo/ (Palermo)

## 2026-12-21
Weekly guide: excluding Damascus, Beirut, Berlin, Palermo and Vietnam are
tied for fewest published articles (7 each) now that last week's run
brought Barcelona to 8. Walking the type ladder (where-to-stay →
best-things-to-do → itinerary → best-time-to-visit → getting-around →
on-a-budget → day-trips-from) against each tied city: all four already have
a–f and are only missing g) day-trips-from-*. Checked each tied city's
research brief before picking, since g) is the first rung where inventing
facts becomes the real risk: `research/city-berlin.md` has no day-trip
content at all (no Potsdam, Sachsenhausen or any excursion destination
anywhere in the brief), so a day-trips-from-berlin guide would mean
inventing one from nothing — ruled out this run. Beirut, Palermo and
Vietnam all do have real day-trip material in their briefs. Continuing the
network's existing rotation order (barcelona → beirut → berlin → palermo →
vietnam, visible throughout this file's history), and with Barcelona done
last week, Beirut is next up among the cities whose research actually
supports the rung.

Added `content/beirut-auto5.py` (`beirut-auto.py` through `beirut-auto4.py`
were already taken) — **Day Trips from Beirut: Jeita Grotto, Byblos &
Harissa** (`/beirut/day-trips-from-beirut/`) — built only from facts in
`research/city-beirut.md` §B3 item 6 and §B5: the combined Jeita
Grotto/Byblos/Harissa route, flagged High confidence and GetYourGuide-
bookable in the brief, with the Jeita Grotto (New7Wonders of Nature
finalist, two-level cave system), Byblos (Crusader-era harbor town) and
Harissa (cable car to the Our Lady of Lebanon statue) facts kept as stated.
The Bekaa Valley wine region is named (Château Ksara, Château Kefraya,
Massaya, Domaine des Tourelles — all from §B4, flagged Medium confidence)
but deliberately not recommended as a day trip: §B5's own safety section
records the UK FCDO advising against all travel to the Beqaa and
Baalbek-Hermel governorates specifically, distinct from the lighter
advisory covering Beirut/Mount Lebanon that the Jeita/Byblos/Harissa route
sits within. Rather than smooth that over, the article names the
distinction explicitly and points to the dated government advisories
instead of making its own safety call — consistent with the "no
independent safety call" framing `where-to-stay-in-beirut` and
`best-things-to-do-in-beirut` already use. No exact entry prices or hours
for Jeita Grotto are stated, since the brief doesn't confirm any — left as
an explicit "check before you go" rather than guessed. Only the `gyg`
affiliate key already used throughout Beirut's existing content appears —
no new program is introduced.

Verified with `python3 build.py` — reports 46 articles (one more than the
45 confirmed before this change), 0 errors.

Note on this run: same known `BIZ_REPOS`-missing issue as every prior run
(see the 2026-08-09 entry for the full explanation) — this sandbox has no
`~/CLAUDE-DEEPSEEK/business website github` checkout, so a plain `python3
build.py` here silently replaces real business/thumbnail photos with
placeholders or hero-image fallbacks across *every* existing city page
that uses an `eats` block or the hub's photo strip, not just Beirut's —
confirmed by running the full rebuild and diffing it against the
committed `docs/`, which showed unrelated photo-loss changes across
Barcelona, Berlin, Chiang Mai, Damascus, Palermo and Vietnam pages too.
Every one of those unrelated changes was reverted with `git checkout --`.
The new article's own page (`docs/beirut/day-trips-from-beirut/`) has no
`eats`-block dependency (it uses only `do`/`book` blocks), so it was kept
as-is from the build. `docs/beirut/index.html` (guide count 8→9, new
"Go deeper" card) and `docs/sitemap.xml` (new URL, inserted after Beirut's
other entries) were hand-patched instead, verified token-by-token with
`git diff --word-diff` to confirm nothing else on either page changed. The
new card's thumbnail (`beirut-taht-el-shajra.jpg`) reuses a real,
already-committed Beirut photo not used as a thumbnail by any of the
hub's other seven cards, rather than guessing at the exact `thumb_pool()`
rotation index — the 2026-09-28 entry found that hand-traced rotation
predictions don't reliably match this site's real build machine. `docs/
index.html` (home page's Beirut guide count, 8→9) was also hand-patched
for consistency, since this run's homepage diff showed it was correct and
isolated (unlike Barcelona's pre-existing stale counter, left untouched
per the 2026-08-24/10-26 precedent of not fixing unrelated drift). Every
other existing page in `docs/` is untouched. Whoever runs `build.py` next
from a machine with `BIZ_REPOS` present should do a full rebuild to
reconcile any drift, including this card's thumbnail.

PIN NEEDED: pin-beirut-daytrips.png -> /beirut/day-trips-from-beirut/ (Beirut)

## 2026-12-14
Weekly guide: excluding Damascus, Barcelona, Beirut, Berlin, Palermo and
Vietnam are tied for fewest published articles (7 each); Chiang Mai is
ahead at 8 after last week's addition. Walking the type ladder
(where-to-stay → best-things-to-do → itinerary → best-time-to-visit →
getting-around → on-a-budget → day-trips-from) against each tied city: all
five already have a–f and are only missing g) day-trips-from-*. Picked
Barcelona (first alphabetically among the tied cities).

Added `content/barcelona-auto4.py` — **The Best Day Trips from Barcelona**
(`/barcelona/day-trips-from-barcelona/`) — built only from facts in
`research/city-barcelona.md` §B3 item 9 (Montserrat: ~1hr out by train plus
rack railway or cable car, the Black Madonna "La Moreneta," the boys'
choir, Sant Jeroni's 1,236m summit — High confidence; Costa Brava as a
GetYourGuide day-trip product — Medium confidence) plus Section A's own
note that Sitges is a real coastal town ~35km SW of Barcelona. The Girona /
Tossa de Mar naming and exact Montserrat phrasing reuse what
`best-things-to-do-in-barcelona` and `3-days-in-barcelona` already
established from the same brief, for consistency. The brief has no
verified train time or fare for Sitges, and no independent-travel schedule
for Girona/Tossa de Mar beyond "a couple of hours" — rather than invent
either, the new guide says so explicitly and points to a booked day trip
or Rodalies instead.

Note on this run: same known issue as every prior run — this environment
doesn't have the `BIZ_REPOS` local photo source directory that
`build.py`'s `eat_photo()`/`thumb_pool()` read from, so a full `python3
build.py` here silently replaces real business photos with hero-image
fallbacks across every existing city page, not just Barcelona's. `python3
build.py` was run and confirmed clean (45 articles, one more than before);
afterward every modified file *except* the new article's own output
directory (`docs/barcelona/day-trips-from-barcelona/`, which has no photo
dependency) was reverted with `git checkout --`. `docs/barcelona/index.html`
(guide count 8→9, new "Go deeper" card using `barcelona-vermuteria-
oxiterraneo.jpg`, continuing the existing 6-photo rotation already visible
on the live page) and `docs/sitemap.xml` (new URL, inserted in place) were
hand-patched to match what a correct build would produce. Every other
existing page in `docs/` is untouched. Whoever runs `build.py` next from a
machine with `BIZ_REPOS` present should do a full rebuild to reconcile any
drift.

PIN NEEDED: pin-barcelona-daytrips.png -> /barcelona/day-trips-from-barcelona/ (Barcelona)

## 2026-12-07
Weekly guide: excluding Damascus, every other city (Barcelona, Beirut,
Berlin, Chiang Mai, Palermo, Vietnam) is tied for fewest published articles
at 7 each. Walking the type ladder (where-to-stay → best-things-to-do →
itinerary → best-time-to-visit → getting-around → on-a-budget →
day-trips-from) for each tied city: Barcelona, Beirut, Berlin, Palermo and
Vietnam all already have a–f and are only missing g) day-trips-from-*.
Chiang Mai is the outlier — thanks to last week's itinerary addition it now
has a–c, but still has no d) best-time-to-visit-chiang-mai, which is an
earlier, more fundamental gap than any other tied city's. Per the ladder's
own framing ("a-c are already done for most cities... keep walking to
d-g"), an earlier unmet rung takes priority over a later bonus rung when
article counts are tied, so Chiang Mai is this week's pick.

Added `content/chiangmai-auto2.py` — **Best Time to Visit Chiang Mai**
(`/chiangmai/best-time-to-visit-chiang-mai/`). Chiang Mai has no single
`research/city-chiangmai.md` in this checkout, but — per the 2026-11-30
entry's own finding — its research is split across topic files instead:
`research/stays.md` (Section 6, "Practical booking tips", explicitly
Chiang Mai) and `research/transport-tours-nomad.md` (4.8, "Burning
season"), both dated 2026-07-18, the same research pass as every other
city brief. Those two sections hold real, specific facts chiangmai.py's
existing intro/FAQ only gestures at: 2026 Yi Peng & Loy Krathong dates
(November 24–25, landing on the same weekend this year), the Songkran 2026
dates (April 13–15) and where the water fights center, specific AQI/PM2.5
figures for burning season (AQI 150–300+, PM2.5 averaging ~100 µg/m³ in
recent years, April 2025's "Very Unhealthy"/"Hazardous" weeks), the
regional-burning-plus-cross-border-smoke cause, concrete health precautions
(IQAir, N95 masks, air purifiers), and the September–October Ping River
flood risk for riverside stays, including 30–50% low-season price drops
with September typically cheapest. All of it written straight from those
two research sections — nothing invented, no prices or dates beyond what's
there.

Verified with `python3 build.py` — reports 44 articles (one more than last
week's 43), and the new page builds clean.

Note on this run, same caveat as 2026-11-16's Beirut entry: this sandbox
has no `BIZ_REPOS` local photo source, so a full rebuild here drops real
business/thumb photos to placeholders across every existing page, not just
Chiang Mai's. To avoid shipping that regression, `docs/` was not bulk
rebuilt. Only the new article's own output directory was kept from the
build; `docs/chiangmai/index.html` (guide count 8→9, a new "Go deeper"
card using the `/assets/heroes/chiangmai.jpg` fallback since no real thumb
is reachable here), `docs/index.html` (home page's Chiang Mai guide count,
also 8→9) and `docs/sitemap.xml` (new URL) were hand-patched to match what
a correct build would produce, preserving every existing page's real
photos untouched. Whoever next runs `build.py` from a machine with
`BIZ_REPOS` present should do a full rebuild to pick up the new page's
real thumbnail and reconcile any other drift.

PIN NEEDED: pin-chiangmai-best-time.png -> /chiangmai/best-time-to-visit-chiang-mai/ (Chiang Mai)

## 2026-11-30
Weekly guide: excluding Damascus, Barcelona, Beirut, Berlin, Palermo and
Vietnam are now all tied for fewest published articles (7 each). Every
prior run's entry excluded Chiang Mai (6 articles) from this count,
reasoning that there's no `research/city-chiangmai.md` in this checkout
and any new Chiang Mai article would mean inventing facts. That reasoning
doesn't hold up on a closer look this run: Chiang Mai's research isn't
missing, it's just split across three topic files instead of one
city-named file — `research/food.md`, `research/stays.md` and
`research/transport-tours-nomad.md` are each explicitly compiled for
Chiang Mai (dated 2026-07-18, same as every other research brief in this
repo) and between them cover khao soi/restaurant specifics, night-market
hours, temple entry fees, Doi Suthep/Sticky Waterfalls logistics, the
ethical-elephant-sanctuary landscape, and transport/cost figures in the
same High/Medium/Low-confidence format as the other cities' briefs. So
Chiang Mai, at 6 published articles, is genuinely the city with the fewest
this run, not an excluded special case like Damascus.

Per the type ladder (where-to-stay → best-things-to-do → itinerary →
best-time-to-visit → getting-around → on-a-budget → day-trips-from),
Chiang Mai has a) `where-to-stay-in-chiang-mai` and b)
`best-things-to-do-in-chiang-mai`, but — unlike every other non-Damascus
city — does **not** have a c) 3-days/itinerary guide yet (its other two
guides, `bangkok-to-chiang-mai` and `chiang-mai-scooter-rental`/
`chiang-mai-digital-nomad-guide`, are getting-there/getting-around/nomad
guides, not an itinerary). So c) is the first unmet type, ahead of
Barcelona/Beirut/Berlin/Palermo/Vietnam's shared next gap at f)
on-a-budget.

Added `content/chiangmai-auto.py` — **3 Days in Chiang Mai: The Perfect
Itinerary** (`/chiangmai/3-days-in-chiang-mai/`) — built from facts already
verified for this site: the temples, khao soi shops, night markets, Doi
Suthep/Sticky Waterfalls logistics and ethical-elephant-sanctuary guidance
already published in `content/chiangmai.py`, cross-checked against
`research/food.md` and `research/transport-tours-nomad.md` for specifics
(hours, fees, prices) not already stated on the site. Left honest rather
than invented: the contested Kanta Elephant Sanctuary and the unverified
"Auntie Pom's" khao soi stall (both flagged Low-confidence in the research)
are not mentioned.

Note on this run: same known `BIZ_REPOS`-missing issue as every prior run
(see the 2026-09-21 entry for the full explanation) — `python3 build.py`
ran clean (43 articles, one more than before), then every modified file
*except* the new article's own output directory
(`docs/chiangmai/3-days-in-chiang-mai/`, which has no photo dependency —
it uses `do`/`compare` blocks, not `eats`, matching `chiangmai.py`'s own
style) was reverted with `git checkout --`. `docs/chiangmai/index.html`
(guide count 7→8, new "Go deeper" card using `chiangmai-hoh-guesthouse.jpg`,
the real thumb `thumb_pool()`'s rotation lands on for this card's position)
and `docs/sitemap.xml` (new URL, inserted where a real build places it)
were hand-patched to match what a correct build would produce. Every other
existing page in `docs/` is untouched. Whoever runs `build.py` next from a
machine with `BIZ_REPOS` present should do a full rebuild to reconcile any
drift, and should also double check whether `research/city-chiangmai.md`
ought to exist as a consolidated file so future runs don't need to
re-derive this.

PIN NEEDED: pin-chiangmai-3days.png -> /chiangmai/3-days-in-chiang-mai/ (Chiang Mai)

## 2026-11-23
Weekly guide: excluding Damascus (kept minimal by design) and Chiang Mai
(still no `research/city-chiangmai.md` in this checkout, so any new Chiang
Mai article would mean inventing facts — excluded from the count entirely,
same as every prior run), Vietnam is now the sole city with the fewest
published articles (6) — last week's run brought Palermo to 7, so
Barcelona, Beirut, Berlin and Palermo are all at 7 now. Per the type
ladder (where-to-stay → best-things-to-do → itinerary → best-time-to-visit
→ getting-around → on-a-budget → day-trips-from), Vietnam has a–e and no
on-a-budget (f) or day-trips-from (g) guide yet, so f) on-a-budget is next.

Added `content/vietnam-auto3.py` (`vietnam-auto.py` and `vietnam-auto2.py`
were already taken) — **Da Nang & Hoi An on a Budget: What It Actually
Costs** (`/vietnam/da-nang-hoi-an-on-a-budget/`) — built only from facts
in `research/city-vietnam.md` and the hotel bands already published in
`content/vietnam.py`/`vietnam-more.py`'s where-to-stay guide (Kon-Tiki
Hostel $6–15, Nhà Bơ Homestay $15–30, Furama Resort Danang $90–160,
Anantara Hoi An Resort $120–200, InterContinental Danang Sun Peninsula
$300+): Section B3's transfer figures (Grab ~300,000–400,000 VND,
taxi ~200,000–500,000 VND, shared shuttle ~130,000 VND/person — all
flagged as a 2023–2024-dated ballpark, not a live fare check), Section B6's
scooter rental (~80,000–150,000 VND/day) and Hoi An bicycle rental
(~20,000 VND/day), and Section B4's tailoring price ($49–150+). Left
honest rather than invented: per-dish food prices, and ticket/tour prices
for the Japanese Covered Bridge, Ba Na Hills, My Son Sanctuary and the
Cẩm Thanh basket boat tour — none of those have a confirmed number in the
research brief, so the article says so explicitly instead of guessing,
same pattern as every prior on-a-budget guide in this network. No new
affiliate program is introduced (agoda, booking, hostelworld, airalo,
safetywing — all already used elsewhere in Vietnam's content).

Note on this run: same known BIZ_REPOS issue as every prior run (this
sandbox has no `~/CLAUDE-DEEPSEEK/business website github` checkout, so a
plain `python3 build.py` makes every featured-business photo on every
existing page fall back to a placeholder, and recomputes guide counts
from whatever's in `content/*.py` today). `build.py` was run and
confirmed clean (42 articles, one more than before, 0 errors), then every
file it touched *except* the new article's own output directory
(`docs/vietnam/da-nang-hoi-an-on-a-budget/`, which has no eats-photo
dependency — it uses only `stays`/`compare`/`ul` blocks) was reverted to
its committed state. `docs/vietnam/index.html` (guide count 7→8, plus a
new "Go deeper" card) and `docs/sitemap.xml` (new URL) were hand-patched
instead. The new card's thumbnail was derived by loading `build.py` as a
module and calling its real `thumb_pool("vietnam")`/`guide_thumb()`
functions directly, with `eat_photo()` monkey-patched to return the
already-committed `docs/assets/eats/vietnam-*.jpg` paths instead of `None`
(simulating `BIZ_REPOS` being present) — this reproduced the exact
algorithm rather than a guess, and gave `vietnam-banh-xeo-ba-duong.jpg`
for the new card at index 6. Every other existing page in `docs/` is
untouched. Whoever runs `build.py` next from a machine with `BIZ_REPOS`
present should do a full rebuild to reconcile any drift.

PIN NEEDED: pin-vietnam-budget.png -> /vietnam/da-nang-hoi-an-on-a-budget/ (Vietnam)

## 2026-11-16
Weekly guide: excluding Damascus (kept minimal by design) and Chiang Mai
(still no `research/city-chiangmai.md` in this checkout, so any new Chiang
Mai article would mean inventing facts — excluded from the count entirely,
same as every prior run), Palermo and Vietnam are tied for fewest
published articles (6 each) now that last week's run brought Berlin to 7.
Per the type ladder (where-to-stay → best-things-to-do → itinerary →
best-time-to-visit → getting-around → on-a-budget → day-trips-from), both
tied cities have a–e and neither yet has an on-a-budget (f) or
day-trips-from (g) guide. Breaking the tie by the network's existing
rotation order (barcelona → beirut → berlin → palermo → vietnam, visible
in this file's own history for the best-time-to-visit, getting-around and
on-a-budget passes), Palermo is next up.

Added `content/palermo-auto3.py` (`palermo-auto.py` and `palermo-auto2.py`
were already taken) — **Palermo on a Budget: What It Actually Costs**
(`/palermo/palermo-on-a-budget/`) — built only from facts in
`research/city-palermo.md`: the Section A2 per-dish prices already
transcribed from each business's own menu board (arancina €1.50 at
Antonello/Il Rosticciere, pane e panelle €1.50–3 at Friggitoria Chiluzzo,
sfincione €7 at Villena, pasta con le cozze €14 at Sicily Street Food,
grilled calamaro €9/caponata €3 at Trattoria Al Sorriso, the "Pranzo
Operaio" €3–5/€10 at Trattoria da Pino, the €27 "Acquario" platter at
Carizzi d'amuri), the Section B2 hotel bands already used in
`content/palermo-more.py`'s where-to-stay guide (A Casa di Amici €25–90,
Skyline Boutique Hotel €60–100, plus the Massimo Plaza/Palazzo Cartari
bands referenced as the "past €100" tier), the Section B5 ~€4 24-hour
AMAT bus ticket and free Centro Storico loop bus, and the Section B1/B3
free sights (the three markets, Quattro Canti, Mondello beach, the
Kalsa's palazzi streets). The existing "don't rent a car" warning already
used in `getting-around-palermo` is reused rather than restated
differently. Several things were deliberately left out rather than
guessed: pani ca meusa/cannoli/granita prices (the brief has no $ or €
figures for any of them), the current Prestia e Comandè shuttle fare and
Punta Raisi airport-train fare, any Cathedral/Palatine Chapel/Teatro
Massimo/Capuchin Catacombs ticket price, and a literal "cheapest month"
claim (the brief's Section B6 gives a climate-and-crowds case for
April–June/September–October but no seasonal pricing data) — all flagged
honestly in the text instead of invented. Only the `booking` affiliate
key already used throughout Palermo's existing content appears — no new
program is introduced.

Note on this run: same known BIZ_REPOS issue as every prior run (this
sandbox has no `~/CLAUDE-DEEPSEEK/business website github` checkout, so a
plain `python3 build.py` makes every featured-business photo on every
existing page fall back to a placeholder, and recomputes guide counts
from whatever's in `content/*.py` today). `build.py` was run and
confirmed clean (41 articles, one more than before, 0 errors), then every
file it touched *except* the new article's own output directory
(`docs/palermo/palermo-on-a-budget/`, which has no eats-photo dependency)
was reverted to its committed state. `docs/palermo/index.html` (guide
count 7→8, plus a new "Go deeper" card) and `docs/sitemap.xml` (new URL)
were hand-patched instead. The new card's thumbnail was derived by
hand-tracing `thumb_pool("palermo")`'s real rotation — hero image, then
`city_slugs()`'s first six eats slugs in harvest order (osteria-mercede,
mamma-lina, antonello-arancine, sicily-street-food, friggitoria-chiluzzo,
trattoria-al-sorriso) — and confirmed exactly against all six of the
hub's existing "Go deeper" cards (each one's committed thumbnail matched
`pool[(i+1) % 7]` precisely) before trusting it for the new card: at
index i=6, `pool[7 % 7]` wraps back to pool slot 0, the hero image
(`/assets/heroes/palermo.jpg`), so that's what the new card uses. Every
other existing page in `docs/` is untouched. Whoever runs `build.py` next
from a machine with `BIZ_REPOS` present should do a full rebuild to
reconcile any drift.

PIN NEEDED: pin-palermo-budget.png -> /palermo/palermo-on-a-budget/ (Palermo)

## 2026-11-09
Weekly guide: excluding Damascus (kept minimal by design) and Chiang Mai
(still no `research/city-chiangmai.md` in this checkout, so any new Chiang
Mai article would mean inventing facts — excluded from the count entirely,
same as every prior run), Berlin, Palermo and Vietnam are tied for fewest
published articles (6 each) now that last week's run brought Beirut to 7
(Barcelona was already at 7). Per the type ladder (where-to-stay →
best-things-to-do → itinerary → best-time-to-visit → getting-around →
on-a-budget → day-trips-from), all three tied cities have a–e and none yet
has an on-a-budget (f) or day-trips-from (g) guide. Breaking the tie by the
network's existing rotation order (barcelona → beirut → berlin → palermo →
vietnam, visible in this file's own history for the best-time-to-visit,
getting-around and on-a-budget passes), Berlin is next up.

Added `content/berlin-auto3.py` (`berlin-auto.py` and `berlin-auto2.py`
were already taken) — **Berlin on a Budget: What It Actually Costs**
(`/berlin/berlin-on-a-budget/`) — built only from facts in
`research/city-berlin.md`: the Section B neighborhood hotel-price bands
(Friedrichshain hostel dorms from ~€24, Kreuzberg ~€70–150, Prenzlauer
Berg ~€90–170, Mitte ~€80–450, Charlottenburg ~€150–400+ — the same bands
already used in `content/berlin-more.py`'s where-to-stay guide), the two
Section B2 named budget hotels already featured there (Heart of Gold
Hostel & Capsules Berlin, ibis Berlin Hauptbahnhof, both Mitte), the four
free sights from Section B's top-10 list (Brandenburg Gate, East Side
Gallery, Holocaust Memorial, Tiergarten) plus the Reichstag dome's
book-ahead-but-free caveat already used in `berlin-more.py`, and the
Section A framing of Sonnenallee/Neukölln as the dataset's single
best-value eating district. Several things were deliberately left out
rather than guessed: any specific döner/currywurst/meal price (the brief
has ratings and review counts for all 15 featured Sonnenallee businesses
but no $ or € figures), the current single BVG ticket price, any Nextbike/
Lime rental price, and the Berlin WelcomeCard's price (the brief itself
flags WelcomeCard pricing as "verify before publishing" — same caveat
already used in `getting-around-berlin`). Neukölln has no hotel-price band
in the brief either, so the budget table says so plainly instead of
inventing one. The Maybachufer Turkish Market's Tuesday/Friday schedule is
kept as a historical note with an explicit "confirm before you plan around
it" flag, matching the brief's own MEDIUM-confidence tag. Only the
`booking` and `gyg` affiliate keys already used throughout Berlin's
existing content appear — no new program is introduced.

Note on this run: same known BIZ_REPOS issue as every prior run (this
sandbox has no `~/CLAUDE-DEEPSEEK/business website github` checkout, so a
plain `python3 build.py` makes every featured-business photo on every
existing page fall back to a placeholder, and recomputes guide counts from
whatever's in `content/*.py` today). `build.py` was run and confirmed clean
(40 articles, one more than before, 0 errors), then every file it touched
*except* the new article's own output directory
(`docs/berlin/berlin-on-a-budget/`, which has no eats-photo dependency) was
reverted to its committed state. `docs/berlin/index.html` (guide count
7→8, plus a new "Go deeper" card) and `docs/sitemap.xml` (new URL) were
hand-patched instead. The new card's thumbnail was derived by hand-tracing
`thumb_pool("berlin")`'s real rotation — hero image, then `city_slugs()`'s
first six eats slugs in harvest order (azzam-restaurant, sanaa-al-yemen,
al-hanan-falafel, falafel-jakoub, malek-al-konafeh, al-madina-markt) — and
confirmed exactly against all six of the hub's existing "Go deeper" cards
(each one's committed thumbnail matched `pool[(i+1) % 7]` precisely) before
trusting it for the new card: at index i=6, `pool[7 % 7]` wraps back to
pool slot 0, the hero image (`/assets/heroes/berlin.jpg`), so that's what
the new card uses. Every other existing page in `docs/` is untouched.
Whoever runs `build.py` next from a machine with `BIZ_REPOS` present should
do a full rebuild to reconcile any drift.

PIN NEEDED: pin-berlin-budget.png -> /berlin/berlin-on-a-budget/ (Berlin)

## 2026-11-02
Weekly guide: excluding Damascus, Beirut, Berlin, Palermo and Vietnam are
all tied for fewest published articles (6 each) now that last week's run
brought Barcelona to 7. Chiang Mai also sits at 6 but was excluded from the
count entirely — there is still no `research/city-chiangmai.md` in this
checkout, so any new Chiang Mai article would mean inventing facts, which
the hard rule forbids. Among the four tied, real-remaining-eligible cities,
all four are tied on the type ladder too: each already has where-to-stay →
best-things-to-do → itinerary → best-time-to-visit → getting-around (a–e),
and none has an on-a-budget (f) or day-trips-from (g) guide yet. Breaking
the tie by the network's existing rotation order (barcelona → beirut →
berlin → palermo → vietnam, visible in this file's own history for the
best-time-to-visit, getting-around and now on-a-budget passes), Beirut is
next up.

Added `content/beirut-auto4.py` (`beirut-auto.py`, `beirut-auto2.py` and
`beirut-auto3.py` were already taken) — **Beirut on a Budget: What It
Actually Costs** (`/beirut/beirut-on-a-budget/`) — built only from facts in
`research/city-beirut.md`: the Section B2 hotel price bands already used
elsewhere in `content/beirut*.py` (Queens Suite Hotel $70–90, The
Smallville Hotel ~$200, Saifi Suites Hotel ~£137, Hotel Albergo ~£380,
InterContinental Phoenicia ~£220, Hamra Urban Gardens left as an
unconfirmed "Budget" tier rather than a guessed number), and the Section B5
cash-and-USD reality (card acceptance inconsistent outside upscale venues,
ATM withdrawals unreliable, bring small crisp USD) as the article's central
budget fact, since that shapes spending here more than any single price.
Two things were deliberately left out rather than guessed: any specific
meal/dish price (Section A has ratings and review counts for all 50
featured businesses but no `$` figures) and any specific taxi/Bolt fare
(Section B5 describes the mechanism — agree the fare, Bolt is metered — but
never states a number). Both gaps are named explicitly in the article
instead of invented. The free-things-to-do section reuses only Section
B3/B1 facts (Corniche, Beirut Souks, Bourj Hammoud wander, Horsh Beirut
with its own access-hours caveat kept intact) and flags that the National
and Sursock museums are self-ticketed without a confirmed entry price. Only
the `booking` and `gyg`-adjacent (none used here) affiliate keys already
used in Beirut's existing content appear — no new program is introduced.

Note on this run: same known BIZ_REPOS issue as every prior run (see the
2026-08-09 entry for the full explanation) — this sandbox has no
`~/CLAUDE-DEEPSEEK/business website github` checkout, so a plain `python3
build.py` makes every featured-business photo on every existing page fall
back to a placeholder or the hero image, and recomputes guide counts from
whatever's in `content/*.py` today. `build.py` was run and confirmed clean
(39 articles, one more than before, 0 errors), then every file it touched
*except* the new article's own output directory
(`docs/beirut/beirut-on-a-budget/`, which has no eats-photo dependency) was
reverted to its committed state. `docs/beirut/index.html` (guide count
7→8, plus a new "Go deeper" card reusing the already-committed, already
on-page `beirut-kahwet-60.jpg` real photo rather than guessing which photo
a BIZ_REPOS-backed thumbnail cycle would have picked) and `docs/sitemap.xml`
(new URL) were hand-patched instead. Every other existing page in `docs/`
is untouched. Whoever runs `build.py` next from a machine with BIZ_REPOS
present should do a full rebuild to reconcile any drift.

PIN NEEDED: pin-beirut-budget.png -> /beirut/beirut-on-a-budget/ (Beirut)

## 2026-10-26
Weekly guide: excluding Damascus, Barcelona, Beirut, Berlin, Palermo and
Vietnam are all tied for fewest published articles (6 each). Chiang Mai has
only 6 too but was excluded from the count entirely — there is no
`research/city-chiangmai.md` in this checkout, so any new Chiang Mai article
would mean inventing facts, which the hard rule forbids. Among the five tied,
real-remaining-eligible cities, all five are also tied on the type ladder:
every one already has where-to-stay → best-things-to-do → itinerary →
best-time-to-visit → getting-around (a–e), and none has an on-a-budget (f)
or day-trips-from (g) guide yet. Breaking the tie by the network's existing
rotation order (barcelona → beirut → berlin → palermo → vietnam, visible in
this file's own history for both the best-time-to-visit and getting-around
passes), Barcelona is next up.

Added `content/barcelona-auto3.py` (`barcelona-auto.py` and
`barcelona-auto2.py` were already taken) — **Barcelona on a Budget: What It
Actually Costs** (`/barcelona/barcelona-on-a-budget/`) — built only from
facts in `research/city-barcelona.md`: the two confirmed menú del día prices
(Chez Lola €12.90, Restaurant l'Andreuenc ~€18, both already featured
businesses in `content/barcelona.py`), the Aerobus airport-transfer price
band (~€6–7, marked Medium confidence in the brief, used as a ballpark not a
quote), and the Section B2 hotel price bands (mid-range ~$157–188, boutique
~$305, luxury ~$938, all High confidence from a live Booking.com fetch).
Two things were deliberately left out rather than guessed: the brief's own
Low–Medium-confidence T-casual metro card price, and any nightly rate for
the budget hostels (Hostal Santa Ana, Somnio Hostels) — the brief lists
their ratings but never captured a price, so the article names them and
says so plainly instead of inventing one. The free-things-to-do and
when-to-go-cheaper sections reuse only Section B3/B6 facts (Gothic Quarter
walking, La Boqueria mornings, Barceloneta beach, winter being both the
quietest and cheapest season) and the overtourism note from B6 to connect
"spend less" with "spend it on the right neighborhoods." Only the `booking`
affiliate key is used, matching every other Barcelona content file — no
`hostelworld`, `agoda`, `12go` or other key gets introduced here since
Barcelona's existing content has never used them.

Note on this run: same known BIZ_REPOS issue as every prior run (see the
2026-08-09 entry for the full explanation) — this sandbox has no
`~/CLAUDE-DEEPSEEK/business website github` checkout, so a plain `python3
build.py` makes every featured-business photo disappear network-wide
(falling back to the repeated hero image or the "no pic" stamp) and the
homepage/city-hub "N guides" counters recompute from whatever's actually in
`content/*.py` today. On inspection, several of those counters in the
currently-committed `docs/` were already stale before this run (e.g. the
homepage's Barcelona/Beirut/Berlin/Palermo/Vietnam city-card counts), which
this run did not attempt to fix — out of scope for a single weekly article,
and not worth a guess at the right number. To avoid shipping the photo
regression or touching that pre-existing drift, `docs/` was **not**
bulk-rebuilt this run. Only the new article's own output directory
(`docs/barcelona/barcelona-on-a-budget/`) was kept from a full local build;
`docs/barcelona/index.html` (guide count 7→8, plus a new "Go deeper" card)
and `docs/sitemap.xml` (new URL) were hand-patched to match what a correct
build would produce, reusing the same real photo (`barcelona-bar-marsella.jpg`)
the thumbnail-cycling logic would have picked for card index 6 of a
6-photo pool. Every other existing page in `docs/` is untouched. The new
article's own eats cards (Chez Lola, Restaurant l'Andreuenc) do fall back to
the "no pic" placeholder here, since there's no prior correct version of
that page to preserve — whoever runs `build.py` next from a machine with
`BIZ_REPOS` present should do a full rebuild to pick up its real photos and
reconcile the pre-existing homepage-counter drift noted above.

PIN NEEDED: pin-barcelona-budget.png -> /barcelona/barcelona-on-a-budget/ (Barcelona)

## 2026-10-19
Weekly guide: excluding Damascus, Vietnam (Da Nang & Hoi An) now has the
fewest published articles (5) of any city — Palermo joined the others at 6
last week. Per the type ladder (where-to-stay → best-things-to-do →
itinerary → best-time-to-visit → getting-around → on-a-budget →
day-trips-from), Vietnam already had a-d (where-to-stay-da-nang-hoi-an,
best-things-to-do-da-nang-hoi-an, da-nang-hoi-an-itinerary,
best-time-to-visit-da-nang-hoi-an) but no getting-around-* guide.
Added `content/vietnam-auto2.py` (`vietnam-auto.py` and `vietnam-more.py`
were already taken) — **Getting Around Da Nang & Hoi An: Airport, Grab &
Scooters** (`/vietnam/getting-around-da-nang-hoi-an/`) — built only from
facts in `research/city-vietnam.md` §B6 ("Getting There & Around"): Da
Nang International Airport (DAD) as the only airport serving both cities,
the airport/Da Nang → Hoi An transfer options (Grab, metered taxi, shared
shuttle) with their research-flagged `[M]`-confidence VND ranges kept as
explicit ballparks rather than stated as settled fares, scooter rental
pricing and the IDP requirement, Mai Linh/Vinasun as the Da Nang taxi
fallback, and Hoi An Ancient Town's walking/motorbike-restricted core with
bicycle rental. 12Go (used elsewhere in the network for inter-city
transport) was deliberately left out — Vietnam's existing content has
never used that affiliate key, and the ladder rule says to use only the
keys a city's content already uses; 12Go is mentioned nowhere since Grab
covers the same transfer and isn't an affiliate program in `config.py`
either. The one hotel-booking "book" block uses `agoda`, already used
throughout `content/vietnam*.py`.

Note on this run: same known BIZ_REPOS issue as every prior run (see the
2026-08-09 entry for the full explanation) — this sandbox has no
`~/CLAUDE-DEEPSEEK/business website github` directory, so `eat_photo()`/
`thumb_pool()` can't find real business photos and a full `python3
build.py` silently swaps every existing "Featured" business photo for a
placeholder card across *every* city page, not just Vietnam's. `build.py`
was run and confirmed clean (37 articles, one more than before, 0 errors),
then every modified file *except* the new article's own output directory
(`docs/vietnam/getting-around-da-nang-hoi-an/`, which has no eats-photo
dependency) was reverted with `git checkout --`. `docs/vietnam/index.html`
(guide count 6→7, new "Go deeper" card) and `docs/sitemap.xml` (new URL,
inserted after Vietnam's other entries) were hand-patched to match what a
correct build would produce. The new card's thumbnail uses
`/assets/heroes/vietnam.jpg` — a real, already-deployed asset also used by
2 of the hub's existing 5 cards — rather than guessing at a specific
`thumb_pool()` rotation index: hand-tracing that rotation against Vietnam's
own existing cards (only 2 real eats slugs exist — `banh-xeo-ba-duong` and
`bun-cha-ca-109` — so the pool should cycle hero/banh-xeo/bun-cha-ca) didn't
actually reproduce all 5 of the already-committed cards' real image
choices, so a guessed index for the 6th card wasn't trustworthy either; the
safe, verified-to-exist hero fallback was used instead. Every other
existing page in `docs/` is untouched. Whoever runs `build.py` next from a
machine with `BIZ_REPOS` present should do a full rebuild to reconcile any
drift (including, possibly, this card's thumbnail).

PIN NEEDED: pin-vietnam-getting-around.png -> /vietnam/getting-around-da-nang-hoi-an/ (Da Nang & Hoi An)

## 2026-10-12
Weekly guide: excluding Damascus, Palermo and Vietnam are now tied for
fewest published articles (5 each) — Berlin joined Barcelona and Beirut at
6 last week. Per the type ladder (where-to-stay → best-things-to-do →
itinerary → best-time-to-visit → getting-around → on-a-budget →
day-trips-from), both tied cities have a-d but neither yet has a
getting-around-* guide. Picked Palermo, alphabetically first of the tied
pair.
Added `content/palermo-auto2.py` (`palermo-auto.py` was already taken by
the best-time-to-visit guide) — **Getting Around Palermo: Airport, Transit
& What to Skip** (`/palermo/getting-around-palermo/`) — built only from
facts in `research/city-palermo.md` §B5 ("Getting there / around"): the
Falcone–Borsellino airport basics (train frequency/hours, the Prestia e
Comandè shuttle, taxi timing), the historic core's walkability plus the
free Centro Storico loop bus and ~€4 AMAT day ticket, and the Wikivoyage
driving warning already used consistently on the Palermo hub and other
Palermo guides. The research brief flags exact current shuttle-bus and
taxi fares as `[CHECK]`/unverified, so the article gives timing and the
"agree the fare first" caveat without stating a number for either.

Note on this run: same known BIZ_REPOS issue as every prior run (see the
2026-09-21 entry for the full explanation) — `python3 build.py` was run and
confirmed clean (36 articles, one more than before), then every modified
file *except* the new article's own output directory
(`docs/palermo/getting-around-palermo/`, which has no photo dependency)
was reverted with `git checkout --`. `docs/palermo/index.html` (guide
count 6→7, new "Go deeper" card) and `docs/sitemap.xml` (new URL, inserted
after Palermo's other entries) were hand-patched to match what a correct
build would produce. The new card's thumbnail
(`palermo-trattoria-al-sorriso.jpg`) was derived by hand-tracing
`thumb_pool()`'s real rotation (hero image, then the 6 eats slugs from the
hub's own featured-eats block, in order) rather than guessed — it's
`pool[(i+1) % len(pool)]` with i=5, landing on pool slot 6
(trattoria-al-sorriso). Every other existing page in `docs/` is untouched.
Whoever runs `build.py` next from a machine with `BIZ_REPOS` present should
do a full rebuild to reconcile any drift.

PIN NEEDED: pin-palermo-getting-around.png -> /palermo/getting-around-palermo/ (Palermo)

## 2026-10-05
Weekly guide: excluding Damascus, Berlin, Palermo and Vietnam are tied for
fewest published articles (5 each) — Barcelona and Beirut are ahead with 6
(last two weeks' getting-around additions) and Chiang Mai has 6. Per the
type ladder (where-to-stay → best-things-to-do → itinerary →
best-time-to-visit → getting-around → on-a-budget → day-trips-from), all
three tied cities have a-d but none yet has a getting-around-* guide.
Picked Berlin, continuing the same alphabetical rotation prior runs have
used among tied cities (Barcelona and Beirut already got their
getting-around guides in the two prior runs; Berlin is next alphabetically
among the remaining tied trio).
Added `content/berlin-auto2.py` (`berlin-auto.py` was already taken by the
best-time-to-visit guide) — **Getting Around Berlin: Airport, Transit &
What to Skip** (`/berlin/getting-around-berlin/`) — built only from facts
in `research/city-berlin.md`'s "Getting there / around" section: the BER
airport basics (Airport Express/FEX frequency and timing, the S9/S45
S-Bahn alternative, regional trains), the BVG network and Berlin's
bikeability, and the Berlin WelcomeCard caveat (the brief itself flags its
pricing as MEDIUM confidence/"verify before publishing," so the article
says to price it against single tickets rather than stating a number).
Nothing else in that section was tagged Low-confidence, so no other caveat
needed leaving out.

Note on this run: same known BIZ_REPOS issue as every prior run (see the
2026-09-21 entry for the full explanation) — `python3 build.py` was run and
confirmed clean (35 articles, one more than before), then every modified
file *except* the new article's own output directory
(`docs/berlin/getting-around-berlin/`, which has no photo dependency) was
reverted with `git checkout --`. `docs/berlin/index.html` (guide count
6→7, new "Go deeper" card) and `docs/sitemap.xml` (new URL, inserted after
Berlin's other entries rather than letting a full rebuild reorder them)
were hand-patched to match what a correct build would produce. The new
card's thumbnail (`berlin-al-madina-markt.jpg`) was derived by hand-tracing
`thumb_pool()`'s real rotation order (hero image, then the first six
distinct eats slugs in `city_slugs()` harvest order whose photo folders
exist) rather than guessed — it's the 7th pool slot, landing on the new
card via `pool[(i+1) % len(pool)]` with i=5. While hand-patching, also
fixed a pre-existing malformed-HTML bug already present in the committed
`docs/berlin/index.html` (a missing `</div>` after "places we vouch for",
left over from some earlier patch) to match what current `build.py` code
actually emits — a one-tag correction, not a content change. Every other
existing page in `docs/` is untouched. Whoever runs `build.py` next from a
machine with `BIZ_REPOS` present should do a full rebuild to reconcile any
drift (including double-checking Berlin's business photo folders).

PIN NEEDED: pin-berlin-getting-around.png -> /berlin/getting-around-berlin/ (Berlin)

## 2026-09-28
Weekly guide: excluding Damascus, Beirut, Berlin, Palermo and Vietnam are
all tied for fewest published articles (5 each) — Barcelona is ahead with
6 (last week's getting-around addition) and Chiang Mai has 6. Per the type
ladder (where-to-stay → best-things-to-do → itinerary → best-time-to-visit
→ getting-around → on-a-budget → day-trips-from), all four tied cities have
a-d but none yet has a getting-around-* guide. Picked Beirut, continuing
the same alphabetical rotation prior runs have used among tied cities
(Barcelona was done last week, Beirut is next alphabetically).
Added `content/beirut-auto3.py` (`beirut-auto.py`/`beirut-auto2.py` were
already taken by the 3-days and best-time-to-visit guides) — **Getting
Around Beirut: Airport, Taxis & What to Skip**
(`/beirut/getting-around-beirut/`) — built only from facts in
`research/city-beirut.md` §B5: the Rafic Hariri airport basics, the
official-taxi-counter-vs-Bolt-at-arrivals caveat, the walkable-within-
neighborhoods-but-patchy-between note, and the cash/USD reality already
used consistently across the other Beirut guides. Nothing in the brief was
tagged Low-confidence for this section, so no caveat needed leaving out.

Note on this run: same known BIZ_REPOS issue as every prior run (see the
2026-09-21 entry for the full explanation) — `python3 build.py` was run and
confirmed clean (34 articles, one more than before), then every modified
file *except* the new article's own output directory
(`docs/beirut/getting-around-beirut/`, which has no photo dependency) was
reverted with `git checkout --`. `docs/beirut/index.html` (guide count
6→7, new "Go deeper" card) and `docs/sitemap.xml` (new URL, inserted after
Beirut's other entries rather than letting a full rebuild reorder them)
were hand-patched to match what a correct build would produce. One honest
gap from the barcelona-getting-around run: that entry claimed to know the
*exact* next photo `thumb_pool()` would rotate to; tracing Beirut's own
harvest order by hand (intro_blocks' 8 eats slugs, then the where-to-eat
article's 15) predicts `falafel-tabbara.jpg` for this slot, but that
contradicts what's actually in the committed hub page today (which shows
`abu-shadi.jpg` for the equivalent card), so at least one business's photo
folder is evidently missing or failing on the real build machine in a way
this sandbox can't detect. Rather than assert false precision, the new
"Go deeper" card uses `beirut-zmrd-social-space.jpg` — a real, already-
committed Beirut asset not used as a thumbnail anywhere else on that page
— acknowledging it may not be bit-for-bit what a from-scratch rebuild
would pick. `docs/index.html` (home page's per-city guide count) was left
untouched, consistent with every prior run. Every other existing page in
`docs/` is untouched. Whoever runs `build.py` next from a machine with
`BIZ_REPOS` present should do a full rebuild to reconcile any drift
(including double-checking which Beirut business photo folders are
actually present).

PIN NEEDED: pin-beirut-getting-around.png -> /beirut/getting-around-beirut/ (Beirut)

## 2026-09-21
Weekly guide: excluding Damascus, Barcelona, Beirut, Berlin, Palermo and
Vietnam are all tied for fewest published articles (5 each) — Chiang Mai
is ahead with 6. Per the type ladder (where-to-stay → best-things-to-do →
itinerary → best-time-to-visit → getting-around → on-a-budget →
day-trips-from), all five tied cities now have a-d (every one has a
best-time-to-visit-* guide as of last week's Vietnam addition); none had a
getting-around-* guide, so that's the type this run adds — the first time
the ladder has reached past best-time-to-visit. Picked Barcelona (first
alphabetically among the tied cities, same tie-break rule as prior runs).
Added `content/barcelona-auto2.py` (`barcelona-auto.py` was already taken
by the best-time-to-visit guide) — **Getting Around Barcelona: Airport,
Metro & What to Skip** (`/barcelona/getting-around-barcelona/`) — built
only from facts in `research/city-barcelona.md` §B5 (the El Prat airport
basics, the Aerobús fare/frequency range, the R2 Nord rail alternative,
the T-casual multi-trip card, and the old-town walkability note already
used consistently across the other Barcelona guides). The research brief's
own Low-confidence item — the exact current T-casual card price — was
left out entirely rather than guessed; the article describes the card
functionally instead.

Note on this run: same known issue as every prior run — this environment
doesn't have the `BIZ_REPOS` local photo source directory that `build.py`'s
`eat_photo()`/`thumb_pool()` read from, so a full `python3 build.py` here
silently replaces real business photos with placeholder cards across every
existing city page, not just Barcelona's. `python3 build.py` was run and
confirmed clean (33 articles, one more than before); afterward every
modified file *except* the new article's own output directory
(`docs/barcelona/getting-around-barcelona/`, which has no photo dependency)
was reverted with `git checkout --`. `docs/barcelona/index.html` (guide
count 6→7, new "Go deeper" card using `barcelona-la-taberna-de-la-
barceloneta.jpg` — the exact photo the real `thumb_pool()` rotation would
pick next, since all of Barcelona's business photos are already committed
in `docs/assets/eats/`) and `docs/sitemap.xml` (new URL, inserted in place
rather than letting the full rebuild reorder every existing entry) were
hand-patched to match what a correct build would produce. `docs/index.html`
(the home page's per-city guide count) was left untouched, consistent with
every prior run — it has been out of sync with the real per-city article
counts since before this run and reconciling it is out of scope for a
single-article patch. Every other existing page in `docs/` is untouched.
Whoever runs `build.py` next from a machine with `BIZ_REPOS` present should
do a full rebuild to reconcile any drift.

PIN NEEDED: pin-barcelona-getting-around.png -> /barcelona/getting-around-barcelona/ (Barcelona)

## 2026-09-14
Weekly guide: with Palermo's best-time-to-visit addition last week, Vietnam
(Da Nang & Hoi An) is now the sole city with the fewest published articles
(4, excluding Damascus by design). Per the type ladder (where-to-stay →
best-things-to-do → itinerary → best-time-to-visit → getting-around →
on-a-budget → day-trips-from), Vietnam already has a-c (where-to-stay,
best-things-to-do, the 4-day itinerary); it had no best-time-to-visit-*
guide, so that's the type this run adds. Added `content/vietnam-auto.py` —
**Best Time to Visit Da Nang & Hoi An**
(`/vietnam/best-time-to-visit-da-nang-hoi-an/`) — built only from facts in
`research/city-vietnam.md`'s Section B7 (the Feb–May dry-season window,
the June–August heat/humidity trade-off, and the well-documented
October–November flood risk in Hoi An's Ancient Town, already used
consistently in the other Vietnam guides).

Note on this run: same known issue as every prior run — this environment
doesn't have the `BIZ_REPOS` local photo source directory that `build.py`'s
`eat_photo()`/`thumb_pool()` read from, so a full `python3 build.py` here
silently replaces real business photos with placeholder cards across every
existing city page, not just Vietnam's. `python3 build.py` was run and
confirmed clean (32 articles, one more than before); afterward every
modified file *except* the new article's own output directory
(`docs/vietnam/best-time-to-visit-da-nang-hoi-an/`, which has no photo
dependency) was reverted with `git checkout --`. `docs/vietnam/index.html`
(guide count 5→6, new "Go deeper" card) and `docs/sitemap.xml` (new URL,
inserted in place rather than letting the full rebuild reorder every
existing entry) were hand-patched — byte-diffed against a full rebuild's
output to confirm the only remaining differences were the known photo
regression — to match what a correct build would produce. Every other
existing page in `docs/` is untouched. Whoever runs `build.py` next from a
machine with `BIZ_REPOS` present should do a full rebuild to reconcile any
drift.

PIN NEEDED: pin-vietnam-best-time.png -> /vietnam/best-time-to-visit-da-nang-hoi-an/ (Vietnam)

## 2026-09-07
Weekly guide: with Berlin's best-time-to-visit addition last week, Palermo
and Vietnam are now tied for fewest published articles (4 each, excluding
Damascus by design). Per the type ladder (where-to-stay → best-things-to-do
→ itinerary → best-time-to-visit → getting-around → on-a-budget →
day-trips-from), both tied cities already have a-c; neither had a
best-time-to-visit-* guide, so that's the type this run adds. Picked
Palermo (first alphabetically among the tied cities, same tie-break rule
as prior runs). Added `content/palermo-auto.py` — **Best Time to Visit
Palermo** (`/palermo/best-time-to-visit-palermo/`) — built only from facts
in `research/city-palermo.md`'s Section B6 (climate/season data) plus the
market-hours and family-run-closure notes already used consistently across
the other Palermo guides (Ballarò hours, Carizzi d'amuri/No zu Totó Tuesday
closures, the Wikivoyage driving warning).

Note on this run: same known issue as every prior run — this environment
doesn't have the `BIZ_REPOS` local photo source directory that `build.py`'s
`eat_photo()`/`thumb_pool()` read from, so a full `python3 build.py` here
silently replaces real business photos with placeholder cards across every
existing city page, not just Palermo's. `python3 build.py` was run and
confirmed clean (31 articles, one more than before); afterward every
modified file *except* the new article's own output directory
(`docs/palermo/best-time-to-visit-palermo/`, which has no photo dependency)
was reverted with `git checkout --`. `docs/palermo/index.html` (guide count
5→6, new "Go deeper" card using `palermo-friggitoria-chiluzzo.jpg` — the
exact photo the real `thumb_pool()` rotation would pick, since all of
Palermo's business photos are already committed in `docs/assets/eats/`)
and `docs/sitemap.xml` (new URL, inserted in place rather than letting the
full rebuild reorder every existing entry) were hand-patched to match what
a correct build would produce. Every other existing page in `docs/` is
untouched. Whoever runs `build.py` next from a machine with `BIZ_REPOS`
present should do a full rebuild to reconcile any drift.

PIN NEEDED: pin-palermo-best-time.png -> /palermo/best-time-to-visit-palermo/ (Palermo)

## 2026-08-31
Weekly guide: with last week's Beirut addition, Berlin, Palermo and Vietnam
are now tied for fewest published articles (4 each, excluding Damascus by
design). Per the type ladder (where-to-stay → best-things-to-do → itinerary
→ best-time-to-visit → getting-around → on-a-budget → day-trips-from), all
three tied cities already have a-c; none had a best-time-to-visit-* guide,
so that's the type this run adds. Picked Berlin (first alphabetically among
the tied cities). Added `content/berlin-auto.py` — **Best Time to Visit
Berlin** (`/berlin/best-time-to-visit-berlin/`) — built only from facts in
`research/city-berlin.md`'s "Best time to visit" section (climate stats)
plus the Berlin Marathon and Christmas-market facts already used
consistently across the other Berlin guides.

Note on this run: same known issue as every prior run — this environment
doesn't have the `BIZ_REPOS` local photo source directory that `build.py`'s
`eat_photo()`/`thumb_pool()` read from, so a full `python3 build.py` here
silently replaces real business photos with placeholder cards across every
existing city page, not just Berlin's. `python3 build.py` was run and
confirmed clean (30 articles, one more than before); afterward every
modified file *except* the new article's own output directory
(`docs/berlin/best-time-to-visit-berlin/`, which has no photo dependency)
was reverted with `git checkout --`. `docs/berlin/index.html` (guide count
5→6, new "Go deeper" card using `berlin-malek-al-konafeh.jpg` — the exact
photo the real `thumb_pool()` rotation would pick, since all 15 Berlin
business photos are already committed in `docs/assets/eats/`) and
`docs/sitemap.xml` (new URL) were hand-patched to match what a correct
build would produce. Every other existing page in `docs/` is untouched.
Whoever runs `build.py` next from a machine with `BIZ_REPOS` present should
do a full rebuild to reconcile any drift.

PIN NEEDED: pin-berlin-best-time.png -> /berlin/best-time-to-visit-berlin/ (Berlin)

## 2026-08-24
Weekly guide: Barcelona pulled ahead last week (5 articles), leaving Beirut,
Berlin, Palermo and Vietnam tied for fewest published articles (4 each,
excluding Damascus by design). Per the type ladder (where-to-stay →
best-things-to-do → itinerary → best-time-to-visit → getting-around →
on-a-budget → day-trips-from), all four tied cities already have a-c; none
had a best-time-to-visit-* guide, so that's the type this run adds. Picked
Beirut (first alphabetically among the tied cities). Added
`content/beirut-auto2.py` (`beirut-auto.py` was already taken by the 3-days
itinerary) — **Best Time to Visit Beirut**
(`/beirut/best-time-to-visit-beirut/`) — built only from facts in
`research/city-beirut.md` §B6 (seasons, temperatures, the July–August
diaspora-crowd trade-off, and the winter price/weather trade-off), plus the
same travel-advisory wording already used consistently across the other
Beirut guides.

Note on this run: same known issue as the 2026-08-09 and 2026-08-17 runs —
this environment doesn't have the `BIZ_REPOS` local photo source directory
that `build.py`'s `eat_photo()`/`thumb_pool()` read from, so a full `python3
build.py` here silently replaces real business photos with
placeholders/hero fallbacks across every existing city page, not just
Beirut's. `python3 build.py` was run and confirmed clean (29 articles, one
more than before), but only in an isolated scratch copy, to verify the new
page builds correctly. `docs/` itself was **not** bulk-rebuilt from that
run. Instead, only the new article's own output directory
(`docs/beirut/best-time-to-visit-beirut/`, which has no photo dependency)
was copied into the real `docs/`; `docs/beirut/index.html` (guide count
5→6, new "Go deeper" card using the already-committed
`beirut-abu-shadi.jpg`, matching the real `thumb_pool()` rotation) and
`docs/sitemap.xml` (new URL) were hand-patched to match what a correct
build would produce. Every other existing page in `docs/` is untouched.
Whoever runs `build.py` next from a machine with `BIZ_REPOS` present should
do a full rebuild to reconcile any drift.

PIN NEEDED: pin-beirut-best-time.png -> /beirut/best-time-to-visit-beirut/ (Beirut)

## 2026-08-17
Weekly guide: Barcelona, Beirut, Berlin, Palermo and Vietnam were tied for
fewest published articles (4 each, excluding Damascus by design). Per the
type ladder (where-to-stay → best-things-to-do → itinerary → best-time-to-
visit → getting-around → on-a-budget → day-trips-from), all five tied cities
already have a-c; none had a best-time-to-visit-* guide, so that's the type
this run adds. Picked Barcelona (first alphabetically among the tied
cities). Added `content/barcelona-auto.py` — **Best Time to Visit
Barcelona** (`/barcelona/best-time-to-visit-barcelona/`) — built only from
facts in `research/city-barcelona.md` §B6 (seasons, temperatures, the
August small-business-closure trade-off, Gràcia's Festa Major, and the
overtourism note already used elsewhere on the Barcelona hub).

Note on this run: this environment doesn't have the `BIZ_REPOS` local photo
source directory that `build.py`'s `eat_photo()`/`thumb_pool()` read from —
same issue as the 2026-08-09 run. A full `python3 build.py` here silently
replaces real business photos with placeholders/hero fallbacks across every
existing city page, not just Barcelona's. To avoid shipping that
regression, `docs/` was **not** bulk-rebuilt this run. Only the new
article's own output directory (`docs/barcelona/best-time-to-visit-
barcelona/`) was kept from the build; `docs/barcelona/index.html` (guide
count 5→6, new "Go deeper" card) and `docs/sitemap.xml` (new URL) were
hand-patched to match what a correct build would produce, using the same
photo (`barcelona-bodega-marin.jpg`, already committed in
`docs/assets/eats/`) that a real build's `thumb_pool()` rotation would have
picked. Every other existing page in `docs/` is untouched. Whoever runs
`build.py` next from a machine with `BIZ_REPOS` present should do a full
rebuild to reconcile any drift.

PIN NEEDED: pin-barcelona-best-time.png -> /barcelona/best-time-to-visit-barcelona/ (Barcelona)

## 2026-08-09
Weekly guide: Beirut had the fewest published articles (3) of any non-Damascus
city, and was missing an itinerary guide (where-to-stay and best-things-to-do
already existed). Added `content/beirut-auto.py` — **3 Days in Beirut: The
Perfect Itinerary** (`/beirut/3-days-in-beirut/`) — built only from facts in
`research/city-beirut.md`.

Note on this run: this environment doesn't have the `BIZ_REPOS` local photo
source directory that `build.py`'s `eat_photo()`/`thumb_pool()` read from, so
a full `python3 build.py` here silently drops real business photos (falls
back to placeholder cards) across *every* existing city page, not just
Beirut's. To avoid shipping that regression, `docs/` was **not** bulk-rebuilt
this run. Instead, only the new article's own output directory was kept from
the build, and `docs/beirut/index.html` (guide count + a new "Go deeper"
card) and `docs/sitemap.xml` (new URL) were hand-patched to match what a
correct build would produce. Every other existing page in `docs/` is
untouched. Whoever runs `build.py` next from a machine with `BIZ_REPOS`
present should do a full rebuild to reconcile any drift.

## 2026-08-10
no-op: all cities covered. Excluding Damascus, every non-Chiang-Mai city
(Barcelona, Beirut, Berlin, Palermo, Vietnam) is tied for fewest published
articles at 4 each, and every one of those tied cities already has a
where-to-stay-*, a best-things-to-do-*, and a 3-days/itinerary guide (plus a
where-to-eat guide). Per the priority rule, no new article was warranted
this run — no content files were added or modified.
