# -*- coding: utf-8 -*-
# BARCELONA — day-trips guide, extending barcelona.py's hub. No CITY block
# here (barcelona.py already owns the hub). All specifics from
# research/city-barcelona.md Section B3 item 9 (Montserrat/Costa Brava,
# High confidence on Montserrat facts, Medium on GYG specifics) and
# Section A's own note that Sitges is a real coastal town ~35km SW of
# Barcelona. Same honesty rules as the rest of the network: no invented
# prices, hours or schedules — where the brief doesn't have one, we say so
# instead of guessing.

PAGES = [

{
 "city":"barcelona", "slug":"day-trips-from-barcelona", "order":8,
 "title":"The Best Day Trips from Barcelona",
 "kicker":"Barcelona · Day trips",
 "dek":"A mountain monastery, a medieval coastal town, and the closest real beach escape — what's worth the trip out, and what we won't guess the schedule for.",
 "description":"The best day trips from Barcelona: Montserrat's mountain monastery, Costa Brava's Girona and Tossa de Mar, and Sitges for an easy beach half-day.",
 "read":"6 min", "updated":"December 2026",
 "related":["best-things-to-do-in-barcelona","getting-around-barcelona","3-days-in-barcelona"],
 "blocks":[
  {"t":"lead","html":"Barcelona is a full trip on its own, but three very different days are worth leaving the city for: a mountain, a medieval coast, and a beach that's barely a detour. Here's what each one actually involves."},
  {"t":"h2","text":"Montserrat: the one almost everyone takes"},
  {"t":"p","html":"Montserrat is a jagged mountain monastery about an hour out of the city, reached by train plus a rack railway or cable car up the final stretch. It's home to the Black Madonna ('La Moreneta') and a centuries-old boys' choir, and if you want to hike rather than just visit the monastery, the summit of Sant Jeroni sits at 1,236m. It's the single most popular reason people leave Barcelona for a day."},
  {"t":"do","items":[
    {"name":"Montserrat","tag":"Half-day to full-day","blurb":"Train plus rack railway or cable car up to the monastery, the Black Madonna, the boys' choir (check if they're singing the day you go), and an optional hike up to Sant Jeroni for anyone who wants more than the monastery itself.","program":"gyg","query":"Montserrat day trip Barcelona","label":"See Montserrat day trips"},
  ]},
  {"t":"tip","head":"Book it as one ticket","html":"The train-plus-cable-car (or rack railway) combination is easier to arrange as a single guided day trip or combo ticket than to piece together yourself on a first visit, especially if you also want the boys' choir timed right."},
  {"t":"h2","text":"Costa Brava: Girona and Tossa de Mar"},
  {"t":"p","html":"A couple of hours northeast of the city, the Costa Brava trades the mountain for the coast. The two names that come up most are cobbled <strong>Girona</strong> and the walled beach town of <strong>Tossa de Mar</strong> — a full day either way, and realistically a choose-one rather than a double-header if you're going independently."},
  {"t":"do","items":[
    {"name":"Costa Brava (Girona & Tossa de Mar)","tag":"A couple of hours northeast","blurb":"Girona for the old town and cathedral; Tossa de Mar for the walled beach town itself. We don't have a verified independent-travel schedule for either, so a single guided day trip is the simpler first-visit option.","program":"gyg","query":"Costa Brava day trip Barcelona","label":"See Costa Brava day trips"},
  ]},
  {"t":"h2","text":"Sitges: the closer beach option"},
  {"t":"p","html":"If a mountain monastery or a two-hour coastal haul is more day than you want, <strong>Sitges</strong> is the closer alternative — a beach town about 35km southwest of the city. We don't have a verified train time or fare for this guide, so check the current Rodalies schedule or book it as a day trip rather than assume a number we haven't confirmed."},
  {"t":"warn","head":"We're not guessing a schedule","html":"This city's research brief doesn't include a freshly checked train time or price for Sitges, or an independent-travel schedule for Girona/Tossa de Mar beyond 'a couple of hours.' Rather than publish a number we can't stand behind, we're leaving it out — verify at Rodalies (rodalies.gencat.cat) or book a guided day trip that handles the logistics for you."},
  {"t":"h2","text":"Do you need a car for any of this?"},
  {"t":"p","html":"No. Montserrat and the Costa Brava are standard train-based (or guided-tour) day trips, not drives, and Sitges sits on a rail line too. A rental car only makes sense if you're leaving Barcelona for several days at once — not for a single day trip out and back."},
  {"t":"book","head":"Compare day-trip options before you commit","html":"GetYourGuide is where both of these are sold as single bookable tickets — useful for seeing what's included (transport, guide, skip-the-line entry) before you decide whether to go independently or guided.","program":"gyg","query":"Barcelona day trip","label":"See Barcelona day trips"},
 ],
 "faq":[
   ("What's the best day trip from Barcelona?",
    "Montserrat — a mountain monastery about an hour out by train plus rack railway or cable car, home to the Black Madonna and a centuries-old boys' choir. It's the single most popular day trip out of the city for a reason."),
   ("Can you visit the Costa Brava from Barcelona without a car?",
    "Yes — Girona and Tossa de Mar, the two Costa Brava towns most people aim for, are both a couple of hours northeast and commonly sold as guided day trips. We don't have a verified independent-travel schedule for this guide, so a booked day trip is the simpler first-visit option."),
   ("Is Sitges worth a day trip from Barcelona?",
    "It's the closest real beach escape, about 35km southwest of the city, and a good option if Montserrat or the Costa Brava feel like too much day. We don't have a confirmed current train time or fare for this guide — check Rodalies directly before you go."),
 ],
},

]
