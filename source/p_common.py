"""Mistake library for the passive voice content bank."""
from common import L

MISTAKES = {
    "wrong_voice": L(
        "Check who does the action. If the subject does it, use the active. If the subject receives it (or the doer is unknown or unimportant), use the passive: be + past participle.",
        "Vérifiez qui fait l'action. Si le sujet la fait, on emploie l'actif. S'il la subit (ou si l'auteur est inconnu ou sans importance), on emploie le passif : be + participe passé."),
    "missing_be_passive": L(
        "The passive always needs BE before the past participle: The report was written, not 'The report written'.",
        "Le passif a toujours besoin de BE devant le participe passé : The report was written, et non « The report written »."),
    "be_tense_passive": L(
        "The tense of the passive is carried by BE: is done (present), was done (past), has been done (present perfect), will be done (future). Choose the form of BE that matches the time words.",
        "Dans le passif, c'est BE qui porte le temps : is done (présent), was done (passé), has been done (present perfect), will be done (futur). Choisissez la forme de BE qui correspond aux marqueurs de temps."),
    "passive_participle": L(
        "After BE in the passive, use the past participle (3rd column), not the past simple: was written (not 'was wrote'), were taken, has been sent.",
        "Après BE au passif, on utilise le participe passé (3e colonne) et non le prétérit : was written (et non « was wrote »), were taken, has been sent."),
    "be_agreement_passive": L(
        "Match BE to the new subject: The email was sent, the emails were sent; the office is cleaned, the offices are cleaned.",
        "Accordez BE avec le nouveau sujet : The email was sent, the emails were sent ; the office is cleaned, the offices are cleaned."),
    "being_missing": L(
        "The continuous passive is BE + being + past participle: The room is being cleaned. The road was being repaired. Without 'being', the sentence becomes active.",
        "Le passif continu se forme avec BE + being + participe passé : The room is being cleaned. The road was being repaired. Sans « being », la phrase redevient active."),
    "been_missing": L(
        "The perfect passive is have/has/had + been + past participle: The contract has been signed. Don't forget 'been'.",
        "Le passif au present perfect se forme avec have/has/had + been + participe passé : The contract has been signed. N'oubliez pas « been »."),
    "active_for_passive": L(
        "The subject doesn't do this action, it receives it, so you need the passive: The meeting was cancelled (someone cancelled it), not 'The meeting cancelled'.",
        "Le sujet ne fait pas l'action, il la subit : il faut donc le passif. The meeting was cancelled (quelqu'un l'a annulée), et non « The meeting cancelled »."),
    "intransitive_passive": L(
        "Verbs with no object (happen, occur, arrive, die, appear, disappear, exist, rise, fall) can't be passive: The accident happened, not 'was happened'.",
        "Les verbes sans complément d'objet (happen, occur, arrive, die, appear, disappear, exist, rise, fall) n'ont pas de passif : The accident happened, et non « was happened »."),
    "by_with": L(
        "Use by for the person or thing that does the action (written by a journalist) and with for the tool or material used (opened with a key, filled with water).",
        "On utilise by pour la personne ou la chose qui fait l'action (written by a journalist) et with pour l'instrument ou la matière (opened with a key, filled with water)."),
    "by_unneeded": L(
        "Leave out 'by + agent' when it's obvious, unknown or unimportant: My car was stolen (not 'by someone'). English uses by only when the doer adds information.",
        "On omet « by + agent » quand il est évident, inconnu ou sans importance : My car was stolen (et non « by someone »). On n'emploie by que si l'auteur apporte une information."),
    "modal_passive_form": L(
        "Modal passive: modal + be + past participle: It must be done. It can be changed. It should be sent today. Not 'must be do', 'should sent'.",
        "Passif avec un modal : modal + be + participe passé : It must be done. It can be changed. It should be sent today. Et non « must be do », « should sent »."),
    "perfect_modal_passive": L(
        "For the past: modal + have been + past participle: It should have been checked. The email might have been deleted.",
        "Pour le passé : modal + have been + participe passé : It should have been checked. The email might have been deleted."),
    "passive_unneeded": L(
        "Here the doer is the natural topic of the sentence, so the active is clearer and more natural: Our team won the award, rather than 'The award was won by our team' (unless you want to focus on the award).",
        "Ici, c'est l'auteur de l'action qui est le vrai sujet de la phrase : l'actif est plus clair et plus naturel. Our team won the award, plutôt que « The award was won by our team » (sauf si l'on veut mettre l'accent sur le prix)."),
    "reporting_form": L(
        "Two patterns: It is said / believed / thought that + clause (It is said that he is rich), or subject + is said / believed + to-infinitive (He is said to be rich). Don't mix them: not 'He is said that he is rich'.",
        "Deux structures : It is said / believed / thought that + proposition (It is said that he is rich), ou sujet + is said / believed + infinitif (He is said to be rich). Ne les mélangez pas : pas de « He is said that he is rich »."),
    "reporting_to_have": L(
        "When the reported action is earlier than the reporting, use to have + past participle: He is believed to have left the country (= people believe that he left).",
        "Quand l'action rapportée est antérieure, on emploie to have + participe passé : He is believed to have left the country (= on pense qu'il a quitté le pays)."),
    "causative_order": L(
        "To say someone else does a service for you: have / get + object + past participle. Word order matters: I had my hair cut (the hairdresser cut it). 'I had cut my hair' means I did it myself, earlier.",
        "Pour dire que quelqu'un fait quelque chose pour vous : have / get + objet + participe passé. L'ordre des mots compte : I had my hair cut (le coiffeur l'a coupé). « I had cut my hair » signifie que vous l'aviez fait vous-même, auparavant."),
    "causative_participle": L(
        "After have / get + object, use the past participle: get my car repaired, have the documents translated (not 'repair', 'translating').",
        "Après have / get + objet, on emploie le participe passé : get my car repaired, have the documents translated (et non « repair », « translating »)."),
    "on_transfer": L(
        "French often uses 'on' where English prefers the passive: On m'a dit = I was told. On a annulé la réunion = The meeting was cancelled. On parle anglais ici = English is spoken here.",
        "Le français emploie souvent « on » là où l'anglais préfère le passif : On m'a dit = I was told. On a annulé la réunion = The meeting was cancelled. On parle anglais ici = English is spoken here."),
    "passive_question_order": L(
        "In passive questions, only the first auxiliary goes before the subject: Is your order being prepared? Has it been sent? Was it signed?",
        "Dans une question au passif, seul le premier auxiliaire se place avant le sujet : Is your order being prepared? Has it been sent? Was it signed?"),
    "said_told": L(
        "With people as the subject, use 'I was told / I was asked / I was given', not 'I was said'. Say has no person object: It was said that..., or I was told that...",
        "Avec une personne comme sujet, on dit « I was told / I was asked / I was given », et non « I was said ». Say n'a pas de complément de personne : It was said that..., ou I was told that..."),
    "se_faire_transfer": L(
        "French 'se faire + infinitif' or 'faire + infinitif' for services becomes have / get + object + past participle: Je me suis fait couper les cheveux = I had / got my hair cut. Je fais réparer ma voiture = I'm having my car repaired.",
        "« Se faire + infinitif » ou « faire + infinitif » pour un service se traduit par have / get + objet + participe passé : Je me suis fait couper les cheveux = I had / got my hair cut. Je fais réparer ma voiture = I'm having my car repaired."),
}
