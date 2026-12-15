"""Shared helpers and the mistake library for the tense content bank."""


def L(en, fr):
    return {"en": en, "fr": fr}


def _item(kind, id, level, ctx, why, **kw):
    d = {"id": id, "type": kind, "level": level, "context": ctx}
    d.update(kw)
    d["explanation"] = why
    return d


def gap(id, level, ctx, text, answers, wrong, why):
    """Fill the gap. text contains ___ and the verb hint in brackets.
    wrong: {likely wrong answer: mistake id}"""
    return _item("gap", id, level, ctx, why, prompt=text, answers=answers,
                 commonWrong=[{"text": k, "mistake": v} for k, v in wrong.items()])


def mcq(id, level, ctx, text, correct, wrong, why):
    """Multiple choice. correct: str. wrong: {option: mistake id}. App shuffles options."""
    opts = [{"text": correct, "correct": True}]
    opts += [{"text": k, "correct": False, "mistake": v} for k, v in wrong.items()]
    return _item("mcq", id, level, ctx, why, prompt=text, options=opts)


def fix(id, level, ctx, sentence, answers, mistake, why):
    """Find and correct the mistake."""
    return _item("fix", id, level, ctx, why, prompt=sentence, answers=answers, mistake=mistake)


def transform(id, level, ctx, instruction, source, answers, why, wrong=None):
    """Rewrite the sentence (negative, question, other tense, combine)."""
    return _item("transform", id, level, ctx, why, instruction=instruction, prompt=source,
                 answers=answers,
                 commonWrong=[{"text": k, "mistake": v} for k, v in (wrong or {}).items()])


NEG = L("Make this sentence negative.", "Mettez cette phrase à la forme négative.")
QUE = L("Make this sentence a question.", "Transformez cette phrase en question.")


MISTAKES = {
    # ---------- general ----------
    "wrong_tense": L(
        "This tense doesn't fit the meaning here. Look at the time words and ask: is the action finished, in progress, repeated, or planned?",
        "Ce temps ne correspond pas au sens ici. Regardez les marqueurs de temps et demandez-vous : l'action est-elle terminée, en cours, habituelle ou prévue ?"),
    "spelling_ing": L(
        "Check the -ing spelling: drop a final silent -e (make → making), double a final consonant after one stressed vowel (run → running, plan → planning), and change -ie to -y (lie → lying).",
        "Vérifiez l'orthographe en -ing : on supprime le -e muet final (make → making), on double la consonne finale après une seule voyelle accentuée (run → running, plan → planning), et -ie devient -y (lie → lying)."),
    "stative_continuous": L(
        "Stative verbs (know, believe, need, want, own, belong, understand, prefer, mean...) describe states, not actions, so they are not normally used in continuous forms.",
        "Les verbes d'état (know, believe, need, want, own, belong, understand, prefer, mean...) décrivent un état et non une action : on ne les emploie normalement pas à la forme continue (be + -ing)."),
    "missing_be": L(
        "Continuous forms need the verb BE before the -ing form: I am working, she was calling, they have been waiting.",
        "Les formes continues ont besoin de l'auxiliaire BE devant la forme en -ing : I am working, she was calling, they have been waiting."),
    "double_aux_main": L(
        "After an auxiliary (do/does/did, will, can...) the main verb stays in the base form, with no -s, no -ed and no 'to'.",
        "Après un auxiliaire (do/does/did, will, can...), le verbe principal reste à la base verbale : pas de -s, pas de -ed et pas de « to »."),
    "word_order_question": L(
        "In questions, the auxiliary comes before the subject: Do you..., Is she..., Have they..., Did he..., Will you...",
        "Dans une question, l'auxiliaire se place avant le sujet : Do you..., Is she..., Have they..., Did he..., Will you..."),

    "missing_do": L(
        "Ordinary verbs need do/does/did to make negatives and questions: I don't eat, Does she work?, We didn't go.",
        "Les verbes ordinaires ont besoin de do/does/did pour la négation et la question : I don't eat, Does she work?, We didn't go."),
    "be_agreement": L(
        "Match BE to the subject: I am, he/she/it is, you/we/they are.",
        "Accordez BE avec le sujet : I am, he/she/it is, you/we/they are."),
    "missing_ing": L(
        "After BE in a continuous form, the verb needs -ing: are holding, not 'are hold'.",
        "Après BE dans une forme continue, le verbe prend -ing : are holding, et non « are hold »."),

    # ---------- present simple ----------
    "third_person_s": L(
        "With he, she, it (or one person/thing), the present simple adds -s or -es: she works, it goes, the manager watches.",
        "Avec he, she, it (ou une seule personne/chose), le présent simple prend un -s ou -es : she works, it goes, the manager watches."),
    "s_with_plural": L(
        "Don't add -s with I, you, we, they or plural subjects: they work, my colleagues live, we need.",
        "Pas de -s avec I, you, we, they ou un sujet au pluriel : they work, my colleagues live, we need."),
    "does_plus_s": L(
        "After does/doesn't the -s has already been used, so the main verb takes no -s: Does she work? She doesn't work.",
        "Après does/doesn't, le -s est déjà porté par l'auxiliaire : le verbe principal reste sans -s. Does she work? She doesn't work."),
    "do_vs_does": L(
        "Use does/doesn't with he, she, it and do/don't with I, you, we, they.",
        "On utilise does/doesn't avec he, she, it et do/don't avec I, you, we, they."),
    "continuous_for_habit": L(
        "For routines, habits, timetables and permanent facts, use the present simple, not the continuous: I check my emails every morning.",
        "Pour les routines, habitudes, horaires et faits permanents, on utilise le présent simple et non la forme continue : I check my emails every morning."),
    "es_spelling": L(
        "Verbs ending in -s, -sh, -ch, -x, -o add -es (watches, goes, fixes); consonant + y becomes -ies (studies, carries).",
        "Les verbes en -s, -sh, -ch, -x, -o prennent -es (watches, goes, fixes) ; consonne + y devient -ies (studies, carries)."),
    "be_plus_base": L(
        "Don't put BE in front of an ordinary present simple verb: say 'I work', not 'I am work'. BE is only used before an -ing form, an adjective or a noun.",
        "Ne mettez pas BE devant un verbe au présent simple : on dit « I work » et non « I am work ». BE s'emploie devant une forme en -ing, un adjectif ou un nom."),

    # ---------- present continuous ----------
    "simple_for_now": L(
        "For an action happening now or around now (a temporary situation), use the present continuous: I'm working on the report at the moment.",
        "Pour une action en cours maintenant ou en ce moment (situation temporaire), on utilise le présent continu : I'm working on the report at the moment."),

    # ---------- present perfect ----------
    "pp_finished_time": L(
        "Don't use the present perfect with a finished time (yesterday, last week, in 2019, two days ago, when I was...). Use the past simple. Careful: the French passé composé does both jobs, English doesn't.",
        "On n'emploie pas le present perfect avec un moment terminé (yesterday, last week, in 2019, two days ago, when I was...). On utilise le prétérit. Attention : le passé composé français couvre les deux cas, pas l'anglais."),
    "past_for_pp": L(
        "When the time period is not finished (today, this week, ever, never, yet, already, so far) or the result matters now, use the present perfect: I've already sent it.",
        "Quand la période n'est pas terminée (today, this week, ever, never, yet, already, so far) ou que le résultat compte maintenant, on utilise le present perfect : I've already sent it."),
    "present_for_duration": L(
        "French uses the present with 'depuis', but English uses the present perfect (simple or continuous) for something that started in the past and is still true: I've worked here since 2020, not 'I work here since 2020'.",
        "Le français utilise le présent avec « depuis », mais l'anglais utilise le present perfect (simple ou continu) pour une situation commencée dans le passé et toujours vraie : I've worked here since 2020, et non « I work here since 2020 »."),
    "for_since": L(
        "Use 'for' with a length of time (for three years, for two hours) and 'since' with a starting point (since 2019, since Monday, since I joined).",
        "On utilise « for » avec une durée (for three years, for two hours) et « since » avec un point de départ (since 2019, since Monday, since I joined)."),
    "wrong_participle": L(
        "The present perfect uses have/has + past participle (3rd column): go-went-GONE, write-wrote-WRITTEN, see-saw-SEEN. Don't use the past simple form.",
        "Le present perfect se construit avec have/has + participe passé (3e colonne) : go-went-GONE, write-wrote-WRITTEN, see-saw-SEEN. N'utilisez pas la forme du prétérit."),
    "have_vs_has": L(
        "Use has with he, she, it and have with I, you, we, they.",
        "On utilise has avec he, she, it et have avec I, you, we, they."),
    "been_vs_gone": L(
        "'She has gone to Paris' means she is there now. 'She has been to Paris' means she went and came back (experience).",
        "« She has gone to Paris » signifie qu'elle y est encore. « She has been to Paris » signifie qu'elle y est allée et revenue (expérience)."),
    "yet_already_position": L(
        "'Already' usually goes between have and the participle (I've already done it); 'yet' goes at the end of negatives and questions (Have you finished yet?).",
        "« Already » se place généralement entre have et le participe (I've already done it) ; « yet » se place en fin de phrase négative ou interrogative (Have you finished yet?)."),

    # ---------- present perfect continuous ----------
    "ppc_for_quantity": L(
        "When you say how many or how much has been completed (three reports, 50 emails), use the present perfect simple, not the continuous: I've written three reports.",
        "Quand on indique combien a été accompli (three reports, 50 emails), on utilise le present perfect simple et non la forme continue : I've written three reports."),
    "pp_for_activity_duration": L(
        "To stress how long an ongoing activity has lasted, or to explain a present result of a recent activity (tired, out of breath), the present perfect continuous is the natural choice: I've been waiting for 20 minutes.",
        "Pour insister sur la durée d'une activité toujours en cours, ou expliquer un résultat visible d'une activité récente (fatigué, essoufflé), le present perfect continu est le choix naturel : I've been waiting for 20 minutes."),
    "been_missing": L(
        "The present perfect continuous needs three parts: have/has + been + -ing. Don't forget 'been'.",
        "Le present perfect continu comporte trois éléments : have/has + been + -ing. N'oubliez pas « been »."),

    # ---------- past simple ----------
    "irregular_past": L(
        "This verb is irregular: learn its past form (go → went, buy → bought, take → took, think → thought). Don't add -ed.",
        "Ce verbe est irrégulier : apprenez sa forme au prétérit (go → went, buy → bought, take → took, think → thought). N'ajoutez pas -ed."),
    "did_plus_past": L(
        "After did/didn't, the main verb goes back to the base form: Did you go? I didn't see it. (not 'Did you went', 'didn't saw')",
        "Après did/didn't, le verbe principal revient à la base verbale : Did you go? I didn't see it. (et non « Did you went », « didn't saw »)."),
    "ed_spelling": L(
        "Check the -ed spelling: stop → stopped, plan → planned, study → studied, but play → played.",
        "Vérifiez l'orthographe en -ed : stop → stopped, plan → planned, study → studied, mais play → played."),
    "pp_for_past": L(
        "A finished time (yesterday, last Monday, in 2018, ago) needs the past simple: I sent it yesterday.",
        "Un moment terminé (yesterday, last Monday, in 2018, ago) demande le prétérit : I sent it yesterday."),
    "was_were": L(
        "Use was with I, he, she, it and were with you, we, they.",
        "On utilise was avec I, he, she, it et were avec you, we, they."),

    # ---------- past continuous ----------
    "past_simple_for_background": L(
        "For an action in progress at a moment in the past, or the background when something else happened, use the past continuous: I was driving when you called.",
        "Pour une action en cours à un moment du passé, ou le décor au moment où autre chose s'est produit, on utilise le prétérit continu (past continuous) : I was driving when you called."),
    "continuous_for_short_action": L(
        "The short action that interrupts (when the phone rang, when he arrived) is in the past simple, not the continuous.",
        "L'action courte qui interrompt (when the phone rang, when he arrived) se met au prétérit simple, pas à la forme continue."),
    "imparfait_transfer": L(
        "The French imparfait is not always the past continuous. For past habits or states, English uses the past simple or 'used to': When I was a student, I lived in Lyon.",
        "L'imparfait français ne correspond pas toujours au past continuous. Pour une habitude ou un état passé, l'anglais emploie le prétérit simple ou « used to » : When I was a student, I lived in Lyon."),

    # ---------- past perfect ----------
    "past_for_earlier_past": L(
        "When one past action happened before another past action or moment, and the order matters, use the past perfect (had + past participle) for the earlier one: When I arrived, the meeting had already started.",
        "Quand une action passée a eu lieu avant une autre action ou un autre moment du passé, et que l'ordre compte, on utilise le past perfect (had + participe passé) pour la plus ancienne : When I arrived, the meeting had already started."),
    "pastperf_unneeded": L(
        "If the actions are told in the order they happened, the past simple is enough: I opened the file and read it.",
        "Si les actions sont racontées dans l'ordre chronologique, le prétérit suffit : I opened the file and read it."),
    "had_participle": L(
        "The past perfect is had + past participle (3rd column): had gone, had written, had left.",
        "Le past perfect se forme avec had + participe passé (3e colonne) : had gone, had written, had left."),
    "pastperfcont_for_duration": L(
        "To show how long an activity had been going on before a past moment, use the past perfect continuous: She had been working there for ten years when she resigned.",
        "Pour exprimer depuis combien de temps une activité durait avant un moment du passé, on utilise le past perfect continu : She had been working there for ten years when she resigned."),
    "imparfait_depuis": L(
        "French uses the imparfait with 'depuis' (J'attendais depuis une heure), but English uses the past perfect continuous: I had been waiting for an hour.",
        "Le français emploie l'imparfait avec « depuis » (J'attendais depuis une heure), mais l'anglais utilise le past perfect continu : I had been waiting for an hour."),

    # ---------- future ----------
    "will_plus_to": L(
        "After will, use the base verb without 'to': I will call, not 'I will to call'.",
        "Après will, on emploie la base verbale sans « to » : I will call, et non « I will to call »."),
    "will_plus_s": L(
        "Will never changes and the verb after it takes no -s: she will send, not 'she will sends'.",
        "Will est invariable et le verbe qui suit ne prend pas de -s : she will send, et non « she will sends »."),
    "future_in_time_clause": L(
        "After when, as soon as, before, after, until, once, if, English uses a present tense, not will, even for the future: I'll call you when I arrive. (French says 'quand j'arriverai', English doesn't.)",
        "Après when, as soon as, before, after, until, once, if, l'anglais utilise un temps du présent et non will, même pour le futur : I'll call you when I arrive. (Le français dit « quand j'arriverai », pas l'anglais.)"),
    "will_for_arrangement": L(
        "For a fixed arrangement with other people (a meeting, an appointment, a booking), use the present continuous: I'm meeting the client on Tuesday.",
        "Pour un rendez-vous ou un arrangement déjà fixé avec d'autres personnes, on utilise le présent continu : I'm meeting the client on Tuesday."),
    "will_for_plan": L(
        "For an intention you decided before speaking, use 'be going to': I'm going to ask for a raise.",
        "Pour une intention décidée avant de parler, on utilise « be going to » : I'm going to ask for a raise."),
    "going_to_for_decision": L(
        "For a decision you make at the moment of speaking, or an offer or promise, use will: 'The printer's jammed.' 'I'll fix it.'",
        "Pour une décision prise au moment où l'on parle, une offre ou une promesse, on utilise will : « The printer's jammed. » « I'll fix it. »"),
    "going_to_missing_be": L(
        "'Going to' needs BE before it: I'm going to, she's going to, they're going to.",
        "« Going to » a besoin de BE devant : I'm going to, she's going to, they're going to."),
    "evidence_prediction": L(
        "When you predict from what you can see now (evidence), use 'be going to': Look at those clouds, it's going to rain.",
        "Pour une prédiction basée sur un indice présent, on utilise « be going to » : Look at those clouds, it's going to rain."),
    "timetable_simple": L(
        "For timetables and schedules (trains, flights, courses, opening hours), use the present simple: The train leaves at 7.15.",
        "Pour les horaires et programmes officiels (trains, vols, cours, heures d'ouverture), on utilise le présent simple : The train leaves at 7.15."),
    "present_simple_for_arrangement": L(
        "For personal arrangements, use the present continuous, not the present simple: We're having dinner with the team on Friday.",
        "Pour un arrangement personnel, on utilise le présent continu et non le présent simple : We're having dinner with the team on Friday."),
    "future_continuous_needed": L(
        "For an action that will be in progress at a moment in the future, use will be + -ing: This time tomorrow I'll be flying to Montreal.",
        "Pour une action qui sera en cours à un moment précis du futur, on utilise will be + -ing : This time tomorrow I'll be flying to Montreal."),
    "future_perfect_needed": L(
        "With 'by' + a future time (by Friday, by the end of the year), use the future perfect for something completed before then: I'll have finished it by Friday.",
        "Avec « by » + un moment futur (by Friday, by the end of the year), on utilise le futur antérieur anglais (will have + participe) pour une action terminée avant ce moment : I'll have finished it by Friday."),
    "will_have_form": L(
        "The future perfect is will have + past participle (never 'will has'): she will have left.",
        "Le future perfect se forme avec will have + participe passé (jamais « will has ») : she will have left."),
    "fpc_needed": L(
        "To say how long an activity will have lasted at a future point, use will have been + -ing: By June, I'll have been working here for ten years.",
        "Pour dire combien de temps une activité aura duré à un moment futur, on utilise will have been + -ing : By June, I'll have been working here for ten years."),
}
