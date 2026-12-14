"""Copy from the approved language document (AP_PCP_Website_Copy_Sept2026) that Tubik's How It Happens build left out.
Used by build_hih_mobile.py (phone pages) and restore.py (laptop build)."""
REPLIES = {
 'home-question-1': ["You tried that. Twice. That’s how you ended up looking for someone with actual authority.",
                     "Right. The people you voted for, whose office is a bus ride away, whose names you know.",
                     "Not theirs to fix. Housing conditions should be a local decision, made locally."],
 'home-question-2': ["That is what winning a vote is supposed to mean.",
                     "Somebody can. And they will—from a building far away you have never been inside."],
 'school-question-1': ["The principal is following a policy somebody else wrote. Keep going up.",
                       "Right. In almost every district in America, you help elect it.",
                       "Hold that thought."],
 'school-question-2': ["Part of it. But one parent in Houston put it more concretely than that.",
                       "Yes. Accountability is not a complaints process. It is a person you can run into.",
                       "There is always a complaints process. That is not the same thing."],
 'water-question-1': ["The state didn’t build it and doesn’t pay for it.",
                      "Not here. This one is municipal.",
                      "Yours. And that turns out to matter enormously."],
 'water-question-2': ["The state didn’t build it and doesn’t pay for it.",
                      "Hold onto that answer. It is the one that unfortunately won.",
                      "That is the answer almost everyone gives. It is not what happened."],
}
WATER_Q1_PROMPT = "Whose water is it?"
OPENING = ["It is not a mystery. It is not a policy debate. It’s the kind of thing where everyone who lives near you already agrees, because everyone who lives near you can see it too.",
           "It just needs fixing."]
LIBRARIAN = "The librarian was fired first."
PAINTS = "The paints went."
BATHROOMS = "The bathrooms got locked for the first twenty minutes of every class, and the last twenty. Children had accidents."
HB1020 = "It mandated the appointment of special judges and prosecutors by state officials in majority-Black Hinds County, which includes the City of Jackson. It also let Capitol Police—a state force—take effective control of policing in part of the city."
SAME_PLOT = "It was the same plot then as the one today."
CLOSING = {
 'eyebrow': "You see it now",
 'title': "That is how stolen power happens. What it looks like.",
 'body': "The rest of this site is the evidence, the people who live it, and how you can join the fight to win power back—and prevent it from being taken in the first place.",
 'cards': [
  ("Tracker", "see the current attempts to steal power right now", "Every bill we can find that takes power from a city—searchable by state, by issue, by what is about to move. In one recent session, 42 states introduced more than 650 of them.", "tracker.html", "#85D590"),
  ("Get involved", "find a fight near you", "A map of where this is happening now, where it already happened, and who is organizing against it. Some need people power. Some need money. Some need one conversation.", "find-your-campaign.html", "#FFD05F"),
  ("Voices", "hear it from people it happened to", "An archive of first-hand accounts. Nobody explaining a policy—people describing their everyday.", "voices.html", "#ABD1FF"),
  ("Timeline", "read the whole 150 years", "Ten eras, from Reconstruction to this legislative session. The methods changed. The purpose did not.", "history.html", "#FFCFEB"),
 ],
 'places_label': "Or learn more about the stories of these three places:",
 'places': [("Houston", "place-houston.html"), ("Jackson", "place-jackson.html"), ("Virginia", "place-virginia.html")],
 'again': "Explore a different decision in a different county",
}

DEED = "Won a vote in a body you elected, in the city where you pay rent and taxes."
DEED_SHORT = "Won a vote in a body you elected"
TAGS = {'home': "Your home", 'school': "Your child’s school", 'water': "Your water"}
WIDEN = ("Widen out", "All three paths arrive here")
BAR = ["The problem", "Your choice", "Your path", "Widen out", "The history", "Where to now"]
BAR_BTN = ("Text-only", "Start over", "Full version")
TL_CAPTION = ("Radical members of the first South Carolina legislature after the war, 1868", "Radical members of the first legislature after the war, South Carolina")
ONLY = {'home': "This is not only Virginia", 'school': "This is not only Houston", 'water': "This is not only Jackson"}
DIFF = "Explore a different county"
