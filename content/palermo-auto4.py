# -*- coding: utf-8 -*-
# PALERMO — day-trips guide, extending palermo.py's hub. No CITY block here
# (palermo.py already owns the hub). All specifics from research/city-palermo.md
# Section B3 #8 and #10 (Monreale, Cefalù, Segesta) — same honesty rules as the
# rest of the network: no invented prices, fares or opening hours beyond what
# the research brief actually states.

PAGES = [

{
 "city":"palermo", "slug":"day-trips-from-palermo", "order":8,
 "title":"The Best Day Trips from Palermo: Monreale, Cefalù & Segesta",
 "kicker":"Palermo · Day trips",
 "dek":"An easy half-day cathedral, a beach town with its own Norman mosaics, and a Doric temple standing alone in open countryside — what each one actually involves.",
 "description":"The best day trips from Palermo: Monreale Cathedral's gold mosaics, the beach town of Cefalù, and the ancient temple at Segesta — honestly compared.",
 "read":"6 min", "updated":"December 2026",
 "related":["best-things-to-do-in-palermo","3-days-in-palermo","getting-around-palermo"],
 "blocks":[
  {"t":"lead","html":"Palermo's historic core is dense enough to fill days on its own, but three trips outside the city are genuinely worth the detour — a mosaic-covered cathedral eight kilometres away, a beach town with a mosaic cathedral of its own, and a 2,500-year-old temple standing by itself in the countryside. None of them need more than a day."},
  {"t":"h2","text":"Monreale: the easy yes"},
  {"t":"do","items":[
    {"name":"Monreale Cathedral","tag":"~8 km, under an hour each way","blurb":"A 12th-century Norman cathedral covered in roughly 6,500 m² of Byzantine-style gold mosaics — one of the greatest Norman monuments anywhere, and close enough to fit into a half-day without disrupting the rest of your plans.","program":"gyg","query":"Monreale Cathedral tour from Palermo","label":"See Monreale tours"},
  ]},
  {"t":"p","html":"This is the one to do if you're short on time or just want a taste of what's outside the city — it's close enough to combine with an ordinary Palermo day rather than needing one of its own."},
  {"t":"h2","text":"Cefalù: a beach, a cathedral, and one of Italy's prettiest old towns"},
  {"t":"do","items":[
    {"name":"Cefalù","tag":"~70 km east","blurb":"A Norman cathedral with its own Byzantine mosaics, a sandy beach, and an old town rated among \"Italy's most beautiful villages.\" A fuller day than Monreale — budget a half-day minimum if you also want time on the sand.","program":"gyg","query":"Cefalu day trip from Palermo","label":"See Cefalù day trips"},
  ]},
  {"t":"h2","text":"Segesta: the one for ancient-history fans"},
  {"t":"do","items":[
    {"name":"Segesta","tag":"~100 km, near Trapani","blurb":"A near-perfectly preserved Doric temple and a Greek theatre, standing alone in open countryside rather than boxed into a city site — a full day out, and the one of the three where a car or a guided tour makes the most difference.","program":"gyg","query":"Segesta day trip from Palermo","label":"See Segesta day trips"},
  ]},
  {"t":"tip","head":"Combining two in one day","html":"Cefalù and Segesta are sometimes sold as a single combined-day tour, but they sit in different directions from Palermo (Cefalù east, Segesta west near Trapani) — check the route on any combo ticket before booking, rather than assuming it's a simple loop."},
  {"t":"warn","head":"We're not guessing a fare or a schedule","html":"This city's research brief doesn't include a freshly checked bus or train fare for Cefalù, or an independent-travel schedule for Segesta beyond \"near Trapani\" — Segesta in particular has no train station of its own, so a guided tour or a rental car is the realistic way to get there. Rather than publish a number we can't stand behind, we're leaving it out — check current times directly or let a booked day trip handle the logistics."},
  {"t":"h2","text":"Do you need a car?"},
  {"t":"p","html":"Not for Monreale or Cefalù — both are standard day-trip or public-transport runs. Wikivoyage flags Palermo's own city driving directly as \"quite dangerous as the rules of the road are not followed,\" so skip a rental for anything inside town. If you do want a car, save it for a trip like Segesta, out in open countryside away from the city traffic."},
  {"t":"book","head":"Compare day-trip options before you commit","html":"GetYourGuide is where all three are sold as single bookable tickets — useful for seeing what's included (transport, guide, skip-the-line entry) before deciding whether to go independently or guided.","program":"gyg","query":"Palermo day trip","label":"See Palermo day trips"},
 ],
 "faq":[
   ("What's the best day trip from Palermo?",
    "Monreale, if you only have a few hours — it's about 8 km out and its 12th-century cathedral, covered in roughly 6,500 m² of Byzantine-style gold mosaics, fits into a half-day without disrupting the rest of your trip. Cefalù and Segesta are better if you have a full day to spend."),
   ("Is Cefalù worth visiting from Palermo?",
    "Yes — it pairs a Norman cathedral with its own Byzantine mosaics, a sandy beach, and an old town rated among Italy's most beautiful villages. About 70 km east of Palermo; budget a half-day minimum if you want time on the sand too."),
   ("Do you need a car to visit Segesta from Palermo?",
    "Not strictly, but it helps. Segesta sits about 100 km away near Trapani, in open countryside with no train station of its own, so most visitors go by rental car or a booked guided day trip rather than piecing together public transport."),
 ],
},

]
