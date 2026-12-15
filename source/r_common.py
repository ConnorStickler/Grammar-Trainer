"""Mistake library for the reported speech content bank."""
from common import L

MISTAKES = {
    "wrong_report": L(
        "Check three things when you report: the tense (usually one step back into the past), the pronouns and time words (from the reporter's point of view), and the word order (no question order in reported questions).",
        "Vérifiez trois choses quand vous rapportez des paroles : le temps (en général un cran plus loin dans le passé), les pronoms et les marqueurs de temps (du point de vue de celui qui rapporte), et l'ordre des mots (pas d'ordre interrogatif dans une question rapportée)."),
    "no_backshift": L(
        "After a past reporting verb (said, told, asked), the tense usually moves one step back: am → was, will → would, can → could, did → had done, have done → had done. 'I'm tired' → She said she was tired.",
        "Après un verbe introducteur au passé (said, told, asked), le temps recule en général d'un cran : am → was, will → would, can → could, did → had done, have done → had done. « I'm tired » → She said she was tired."),
    "backshift_form": L(
        "Use the right backshifted form: present simple → past simple, present continuous → past continuous, past simple / present perfect → past perfect (had + past participle), will → would, can → could, may → might, must → had to (or must).",
        "Utilisez la bonne forme : présent simple → prétérit, présent continu → past continuous, prétérit / present perfect → past perfect (had + participe passé), will → would, can → could, may → might, must → had to (ou must)."),
    "unneeded_backshift": L(
        "You don't have to change the tense when the reporting verb is in the present (She says she's busy) or when the statement is still true now (He told me he lives in Lyon).",
        "On n'est pas obligé de changer le temps quand le verbe introducteur est au présent (She says she's busy) ou quand l'information est toujours vraie (He told me he lives in Lyon)."),
    "pronoun_shift": L(
        "Change the pronouns and possessives to fit who is reporting: 'I love my job,' Anna said → Anna said (that) she loved her job.",
        "Adaptez les pronoms et les possessifs à la personne qui rapporte : « I love my job », Anna said → Anna said (that) she loved her job."),
    "time_words": L(
        "Time and place words change when the moment has passed: today → that day, tomorrow → the next day / the following day, yesterday → the day before / the previous day, next week → the following week, ago → before, here → there, this → that.",
        "Les marqueurs de temps et de lieu changent quand le moment est passé : today → that day, tomorrow → the next day / the following day, yesterday → the day before / the previous day, next week → the following week, ago → before, here → there, this → that."),
    "say_tell": L(
        "Tell needs a person after it: She told me / told the team that... Say doesn't take a person directly: She said (that)..., or She said to me... Not 'She said me' or 'She told that'.",
        "Tell est suivi d'une personne : She told me / told the team that... Say ne prend pas de personne directement : She said (that)..., ou She said to me... Et non « She said me » ou « She told that »."),
    "question_order": L(
        "Reported questions use normal statement order, with no do/does/did and no question mark: 'Where do you live?' → He asked where I lived (not 'where did I live').",
        "Les questions rapportées gardent l'ordre de la phrase affirmative, sans do/does/did ni point d'interrogation : « Where do you live? » → He asked where I lived (et non « where did I live »)."),
    "if_whether": L(
        "Yes/no questions are reported with if or whether: 'Are you coming?' → She asked if / whether I was coming. Don't leave it out and don't use 'that'.",
        "Les questions fermées (oui/non) se rapportent avec if ou whether : « Are you coming? » → She asked if / whether I was coming. Ne l'omettez pas et n'utilisez pas « that »."),
    "command_to": L(
        "Report orders and requests with tell / ask + person + to + base verb: 'Please wait' → She asked me to wait. Negative: not to: 'Don't be late' → He told us not to be late.",
        "On rapporte les ordres et les demandes avec tell / ask + personne + to + base verbale : « Please wait » → She asked me to wait. Négation : not to : « Don't be late » → He told us not to be late."),
    "command_that": L(
        "Don't report a command with 'that' + imperative or with 'say': not 'He said me to wait' or 'He told that I wait'. Use He told me to wait.",
        "On ne rapporte pas un ordre avec « that » + impératif ni avec « say » : pas de « He said me to wait » ni « He told that I wait ». On dit He told me to wait."),
    "reporting_verb_pattern": L(
        "Each reporting verb has its own pattern. + to-infinitive: agree, offer, promise, refuse, threaten. + person + to: advise, ask, invite, remind, warn, persuade. + -ing: deny, admit, recommend, suggest. + preposition + -ing: apologise for, insist on, accuse someone of, blame someone for.",
        "Chaque verbe introducteur a sa construction. + infinitif : agree, offer, promise, refuse, threaten. + personne + to : advise, ask, invite, remind, warn, persuade. + -ing : deny, admit, recommend, suggest. + préposition + -ing : apologise for, insist on, accuse someone of, blame someone for."),
    "suggest_pattern": L(
        "Suggest is never followed by a person + to: not 'He suggested me to go'. Use suggest + -ing (He suggested going), or suggest (that) + subject + base verb / should (He suggested that I go / should go).",
        "Suggest n'est jamais suivi de personne + to : pas de « He suggested me to go ». On dit suggest + -ing (He suggested going), ou suggest (that) + sujet + base verbale / should (He suggested that I go / should go)."),
    "dire_transfer": L(
        "French 'dire à quelqu'un de faire' = tell someone to do (not 'say to someone to do'). 'Demander à quelqu'un de faire' = ask someone to do. 'Il m'a demandé si...' = He asked me if...",
        "« Dire à quelqu'un de faire » = tell someone to do (et non « say to someone to do »). « Demander à quelqu'un de faire » = ask someone to do. « Il m'a demandé si... » = He asked me if..."),
    "concordance_transfer": L(
        "French has the same tense sequence (Il a dit qu'il était fatigué / qu'il viendrait / qu'il avait fini). Copy it: He said he was tired / he would come / he had finished. Il a dit qu'il viendrait = would, not will.",
        "Le français connaît la même concordance des temps (Il a dit qu'il était fatigué / qu'il viendrait / qu'il avait fini). Reproduisez-la : He said he was tired / he would come / he had finished. Il a dit qu'il viendrait = would, et non will."),
}
