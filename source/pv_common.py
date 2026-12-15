"""Mistake library for the phrasal verbs content bank."""
from common import L

MISTAKES = {
    "wrong_phrasal": L(
        "Check both parts: the verb and the particle (up, out, off, on...). Changing the particle changes the meaning: look up (in a dictionary), look after (take care of), look for (search).",
        "Vérifiez les deux parties : le verbe et la particule (up, out, off, on...). Changer la particule change le sens : look up (chercher dans un dictionnaire), look after (s'occuper de), look for (chercher)."),
    "pronoun_position": L(
        "With separable verbs, a pronoun (it, them, him, her) MUST go between the verb and the particle: turn it off, pick them up. Not 'turn off it'. A noun can go either side: turn off the light / turn the light off.",
        "Avec les verbes séparables, un pronom (it, them, him, her) se place OBLIGATOIREMENT entre le verbe et la particule : turn it off, pick them up. Pas « turn off it ». Un nom peut se placer avant ou après : turn off the light / turn the light off."),
    "inseparable_split": L(
        "Some phrasal verbs can't be split: the object always comes after the particle. Look after the children, look after them (not 'look them after'). Others: get over, run into, come across, look for, deal with.",
        "Certains verbes à particule sont inséparables : le complément vient toujours après la particule. Look after the children, look after them (et non « look them after »). Autres : get over, run into, come across, look for, deal with."),
    "three_part": L(
        "Three-part verbs keep all three words together, object at the end: get on with, put up with, come up with, run out of, look forward to, catch up with. I can't put up with the noise.",
        "Les verbes en trois parties gardent les trois mots ensemble, complément à la fin : get on with, put up with, come up with, run out of, look forward to, catch up with. I can't put up with the noise."),
    "forward_to_ing": L(
        "In look forward to, to is a preposition: follow it with a noun or -ing, not the base verb. I look forward to hearing from you (not 'to hear').",
        "Dans look forward to, to est une préposition : on le fait suivre d'un nom ou de -ing, pas de la base verbale. I look forward to hearing from you (et non « to hear »)."),
    "particle_up": L(
        "Up often means completely or more: use up, eat up, fill up, tidy up, speed up. It can also mean appear or start: come up, set up, turn up (arrive).",
        "Up signifie souvent complètement ou davantage : use up, eat up, fill up, tidy up, speed up. Il peut aussi signifier apparaître ou commencer : come up, set up, turn up (arriver)."),
    "particle_out": L(
        "Out often means to the end, gone, or discovered: run out (none left), sell out, find out (discover), work out (solve), point out (show), fill out (a form).",
        "Out signifie souvent jusqu'au bout, épuisé, ou découvert : run out (ne plus en avoir), sell out, find out (découvrir), work out (résoudre), point out (signaler), fill out (un formulaire)."),
    "particle_off": L(
        "Off often means leaving, stopping or cancelling: set off (leave), take off (leave the ground), switch off, call off (cancel), put off (postpone), lay off (dismiss).",
        "Off signifie souvent partir, arrêter ou annuler : set off (partir), take off (décoller), switch off, call off (annuler), put off (reporter), lay off (licencier)."),
    "put_off": L(
        "Put off = postpone (reporter): They put off the meeting until Friday. Call off = cancel (annuler). Put off + -ing: Stop putting off calling her.",
        "Put off = reporter : They put off the meeting until Friday. Call off = annuler. Put off + -ing : Stop putting off calling her."),
    "turn_down": L(
        "Turn down = refuse an offer or reduce the volume: She turned down the job. Turn the music down. Turn up = increase, or arrive. Turn off = switch off.",
        "Turn down = refuser une offre ou baisser le volume : She turned down the job. Turn the music down. Turn up = augmenter, ou arriver. Turn off = éteindre."),
    "find_out": L(
        "Find out = discover information you didn't know (apprendre, découvrir): I found out that the meeting was cancelled. Not 'I knew that' for a new discovery.",
        "Find out = découvrir, apprendre une information : I found out that the meeting was cancelled. Pas « I knew that » pour une information nouvelle."),
    "give_up": L(
        "Give up = stop doing something, or stop trying (abandonner, arrêter): I gave up smoking. Don't give up! Followed by a noun or -ing.",
        "Give up = arrêter, abandonner : I gave up smoking. Don't give up! Suivi d'un nom ou de -ing."),
    "people_verbs": L(
        "Get on (well) with = have a good relationship. Fall out (with) = argue and stop being friends. Make up = become friends again. Bring up = raise a child, or mention a topic. Look up to = admire.",
        "Get on (well) with = bien s'entendre avec. Fall out (with) = se brouiller. Make up = se réconcilier. Bring up = élever un enfant, ou aborder un sujet. Look up to = admirer."),
    "carry_on": L(
        "Carry on / go on = continue, followed by -ing or with + noun: Carry on working. Go on with your story. Go on to + verb = do something next.",
        "Carry on / go on = continuer, suivis de -ing ou de with + nom : Carry on working. Go on with your story. Go on to + verbe = passer à autre chose ensuite."),
    "register": L(
        "Phrasal verbs are more informal than one-word verbs. In formal writing, prefer: postpone (put off), cancel (call off), discover (find out), continue (carry on), tolerate (put up with), investigate (look into).",
        "Les verbes à particule sont plus familiers que leurs équivalents en un mot. À l'écrit soutenu, préférez : postpone (put off), cancel (call off), discover (find out), continue (carry on), tolerate (put up with), investigate (look into)."),
    "multiple_meanings": L(
        "Many phrasal verbs have several meanings: take off (a plane leaves / remove clothes / become successful), pick up (lift / collect someone / learn informally), make up (invent / become friends again).",
        "Beaucoup de verbes à particule ont plusieurs sens : take off (décoller / enlever un vêtement / décoller, réussir), pick up (ramasser / aller chercher quelqu'un / apprendre sur le tas), make up (inventer / se réconcilier)."),
    "french_literal": L(
        "Don't translate word by word from French. Monter dans le bus = get on the bus; descendre = get off; essayer un vêtement = try on; mettre = put on; enlever = take off; chercher un mot = look up.",
        "Ne traduisez pas mot à mot depuis le français. Monter dans le bus = get on the bus ; descendre = get off ; essayer un vêtement = try on ; mettre = put on ; enlever = take off ; chercher un mot = look up."),
}
