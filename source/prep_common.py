"""Mistake library for the prepositions of time and place content bank."""
from common import L

MISTAKES = {
    "wrong_preposition": L(
        "Check what kind of word follows: a clock time or a point (at), a day or a surface (on), a longer period or an enclosed space (in), a duration (for), a starting point (since), a deadline (by).",
        "Regardez ce qui suit : une heure ou un point (at), un jour ou une surface (on), une période plus longue ou un espace fermé (in), une durée (for), un point de départ (since), une date limite (by)."),
    "at_clock": L(
        "At + clock times and points in time: at 9 o'clock, at noon, at night, at the weekend (British; on the weekend in American English), at Christmas, at the moment.",
        "At + une heure ou un moment précis : at 9 o'clock, at noon, at night, at the weekend (britannique ; on the weekend en américain), at Christmas, at the moment."),
    "on_days": L(
        "On + days and dates: on Monday, on Friday mornings, on 12 March, on my birthday, on Christmas Day.",
        "On + jours et dates : on Monday, on Friday mornings, on 12 March, on my birthday, on Christmas Day."),
    "in_periods": L(
        "In + months, years, seasons, centuries and parts of the day: in August, in 1995, in summer, in the morning, in the 1990s.",
        "In + mois, années, saisons, siècles et parties de la journée : in August, in 1995, in summer, in the morning, in the 1990s."),
    "no_prep_next_last": L(
        "No preposition before next, last, this, every, tomorrow, yesterday: next Monday, last year, this morning, every Friday (not 'on next Monday').",
        "Pas de préposition devant next, last, this, every, tomorrow, yesterday : next Monday, last year, this morning, every Friday (et non « on next Monday »)."),
    "for_since": L(
        "For + a length of time (for ten years, for two hours). Since + the starting point (since 2019, since Monday, since I was a child). Both usually go with the present perfect.",
        "For + une durée (for ten years, for two hours). Since + le point de départ (since 2019, since Monday, since I was a child). Les deux s'emploient en général avec le present perfect."),
    "during_while": L(
        "During + a noun (during the film, during the meeting). While + subject + verb (while you were out, while I was working).",
        "During + un nom (during the film, during the meeting). While + sujet + verbe (while you were out, while I was working)."),
    "ago_form": L(
        "Ago goes after the period and takes the past simple: I met her ten years ago (not 'since ten years' or 'there are ten years').",
        "Ago se place après la durée et s'emploie avec le prétérit : I met her ten years ago (et non « since ten years » ni « there are ten years »)."),
    "by_until": L(
        "By = not later than, a deadline (send it by Friday). Until / till = up to that moment, something continues (the shop is open until 8; I'll wait until six).",
        "By = au plus tard, une date limite (send it by Friday). Until / till = jusqu'à ce moment, une action qui continue (the shop is open until 8 ; I'll wait until six)."),
    "on_time_in_time": L(
        "On time = at the planned time, punctual (the train left on time). In time = early enough, before it's too late (we got there just in time).",
        "On time = à l'heure prévue, ponctuel (the train left on time). In time = assez tôt, avant qu'il soit trop tard (we got there just in time)."),
    "at_point": L(
        "At + a point or a place where something happens: at home, at work, at the station, at the door, at the bus stop, at a meeting, at the doctor's.",
        "At + un point ou un lieu où se passe quelque chose : at home, at work, at the station, at the door, at the bus stop, at a meeting, at the doctor's."),
    "in_enclosed": L(
        "In + an enclosed space or an area: in the room, in the car, in Lyon, in France, in the city centre, in the garden.",
        "In + un espace fermé ou une zone : in the room, in the car, in Lyon, in France, in the city centre, in the garden."),
    "on_surface": L(
        "On + a surface or a line: on the table, on the wall, on the sofa, on the floor, on the third floor, on the coast. Also on public transport: on the bus, on the train, on a plane.",
        "On + une surface ou une ligne : on the table, on the wall, on the sofa, on the floor, on the third floor, on the coast. Et pour les transports en commun : on the bus, on the train, on a plane."),
    "arrive_in_at": L(
        "Arrive in + a city or country (arrive in Paris), arrive at + a building or a point (arrive at the hotel, at the airport). Never 'arrive to'.",
        "Arrive in + une ville ou un pays (arrive in Paris), arrive at + un bâtiment ou un point (arrive at the hotel, at the airport). Jamais « arrive to »."),
    "go_home": L(
        "Home takes no to after verbs of movement: go home, come home, get home (not 'go to home'). But: at home (no movement).",
        "Home ne prend pas to après un verbe de mouvement : go home, come home, get home (et non « go to home »). Mais : at home (sans mouvement)."),
    "into_onto": L(
        "Into and onto show movement from outside to inside or onto a surface: walk into the room, jump onto the stage. For a position with no movement, use in or on: the keys are on the table.",
        "Into et onto expriment un mouvement vers l'intérieur ou sur une surface : walk into the room, jump onto the stage. Pour une position sans mouvement, on emploie in ou on : the keys are on the table."),
    "transport_by": L(
        "By + transport, with no article: by car, by bike, by train, by plane. But on foot, and in my car / on the 8:15 train when there is an article or a possessive.",
        "By + moyen de transport, sans article : by car, by bike, by train, by plane. Mais on foot, et in my car / on the 8:15 train avec un article ou un possessif."),
    "get_in_on": L(
        "Get in / get out of a car or a taxi (small, you sit down). Get on / get off a bus, train, plane or bike (big, or you stand / sit on it).",
        "Get in / get out of pour une voiture ou un taxi (petit, on s'assoit). Get on / get off pour un bus, un train, un avion ou un vélo (grand, ou on est dessus)."),
    "position_words": L(
        "Next to (à côté de), between A and B (entre deux), among (parmi plusieurs), opposite (en face de, de l'autre côté), in front of (devant), behind (derrière), above (au-dessus de), under / below (sous).",
        "Next to (à côté de), between A and B (entre deux), among (parmi plusieurs), opposite (en face de, de l'autre côté), in front of (devant), behind (derrière), above (au-dessus de), under / below (sous)."),
    "fixed_phrases": L(
        "Some phrases are fixed: at the top / bottom / end / beginning (of), in the end (= finally), in the photo / picture, on the phone, on the internet, on TV, at university, at school.",
        "Certaines expressions sont figées : at the top / bottom / end / beginning (of), in the end (= finalement), in the photo / picture, on the phone, on the internet, on TV, at university, at school."),
    "french_a": L(
        "French à has several translations: at for a point (à la gare = at the station, à 9 h = at 9), in for a city or country (à Paris = in Paris), to for movement (je vais à Paris = I'm going to Paris).",
        "Le « à » français a plusieurs traductions : at pour un point (à la gare = at the station, à 9 h = at 9), in pour une ville ou un pays (à Paris = in Paris), to pour un déplacement (je vais à Paris = I'm going to Paris)."),
    "french_dans": L(
        "Dans is not always in: dans le bus / le train = on the bus / the train; dans deux semaines = in two weeks (after two weeks from now); dans la rue = in (or on) the street.",
        "« Dans » ne se traduit pas toujours par in : dans le bus / le train = on the bus / the train ; dans deux semaines = in two weeks (d'ici deux semaines) ; dans la rue = in (ou on) the street."),
    "french_depuis": L(
        "Depuis + present in French becomes the present perfect + for / since in English: J'attends depuis deux heures = I've been waiting for two hours. Depuis 2019 = since 2019. Never 'from' or the present simple.",
        "Depuis + présent devient en anglais present perfect + for / since : J'attends depuis deux heures = I've been waiting for two hours. Depuis 2019 = since 2019. Jamais « from » ni le présent simple."),
    "french_pendant": L(
        "Pendant + a length of time = for (pendant trois ans = for three years). Pendant + a noun = during (pendant le film = during the film). Pendant que + clause = while.",
        "Pendant + une durée = for (pendant trois ans = for three years). Pendant + un nom = during (pendant le film = during the film). Pendant que + proposition = while."),
}
