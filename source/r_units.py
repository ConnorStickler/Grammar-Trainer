from common import L, gap, mcq, fix, transform
from m_common import unit, card

REP = L("Report what was said.", "Rapportez les paroles.")


def both(*sents):
    """Accept each reported sentence with and without 'that'."""
    out = []
    for s in sents:
        out.append(s)
        if " that " in s:
            out.append(s.replace(" that ", " ", 1))
    return out


BACKSHIFT = unit(
    id="reported_statements",
    name=L("Reported statements: tense changes", "Discours rapporté : la concordance des temps"),
    group="statements",
    levels=["B1", "B2"],
    timeline=None, scale=None,
    summary=L(
        "When the reporting verb is in the past (said, told), the tense of what was said usually moves one step back into the past, and pronouns change to fit the reporter.",
        "Quand le verbe introducteur est au passé (said, told), le temps des paroles rapportées recule en général d'un cran dans le passé, et les pronoms s'adaptent à la personne qui rapporte."),
    form={
        "affirmative": {"pattern": "subject + said (that) + subject + backshifted verb",
                        "examples": ["'I'm busy.' → She said (that) she was busy.", "'We'll call you.' → They said they would call me."]},
        "negative": {"pattern": "subject + said (that) + subject + backshifted negative",
                     "examples": ["'I don't know.' → He said he didn't know.", "'I haven't seen it.' → She said she hadn't seen it."]},
        "question": {"pattern": "(see reported questions)",
                     "examples": ["What did she say? She said she was busy."]},
    },
    formNote=L(
        "am/is → was · do → did · am doing → was doing · did / have done → had done · will → would · can → could · may → might · must → had to. Could, would, should, might and had done don't change. 'That' is optional.",
        "am/is → was · do → did · am doing → was doing · did / have done → had done · will → would · can → could · may → might · must → had to. Could, would, should, might et had done ne changent pas. « That » est facultatif."),
    uses=[
        {"label": L("Present → past", "Présent → passé"), "example": "'I work in sales.' → He said he worked in sales."},
        {"label": L("Past / present perfect → past perfect", "Prétérit / present perfect → past perfect"), "example": "'I sent it.' → She said she had sent it."},
        {"label": L("will / can → would / could", "will / can → would / could"), "example": "'I'll help.' → He said he would help."},
        {"label": L("No change after a present reporting verb", "Pas de changement après un verbe introducteur au présent"), "example": "She says she's running late."},
    ],
    signalWords=["said", "told", "explained", "replied", "mentioned", "says"],
    frenchTip=L(
        "French follows the same logic (concordance des temps): Il a dit qu'il était fatigué = He said he was tired. Il a dit qu'il viendrait = He said he would come. Il a dit qu'il avait fini = He said he had finished.",
        "Le français suit la même logique (concordance des temps) : Il a dit qu'il était fatigué = He said he was tired. Il a dit qu'il viendrait = He said he would come. Il a dit qu'il avait fini = He said he had finished."),
    commonMistakes=["no_backshift", "backshift_form", "pronoun_shift", "unneeded_backshift", "concordance_transfer"],
    flashcards={
        "starter": [
            card("'I will call you' → She said...", "« I will call you » → She said...", "She said she would call me."),
            card("'I have finished' → He said...", "« I have finished » → He said...", "He said he had finished."),
            card("will / can / may in reported speech?", "will / can / may au discours rapporté ?", "would / could / might"),
        ],
        "makeYourOwn": [
            L("Report two things a colleague or friend told you this week.", "Rapportez deux choses qu'un collègue ou un ami vous a dites cette semaine."),
        ],
    },
    items=[
        gap("rs01", "B1", "work", "'I'm tired.' → Sarah said she ___ (be) tired.", ["was"],
            {"is": "no_backshift", "were": "backshift_form", "has been": "backshift_form"},
            L("am → was.", "am → was.")),
        gap("rs02", "B1", "work", "'I'll send it tomorrow.' → He said he ___ (send) it the next day.", ["would send", "'d send"],
            {"will send": "no_backshift", "sent": "backshift_form", "would sent": "backshift_form"},
            L("will → would.", "will → would.")),
        mcq("rs03", "B1", "work", "'I can't come to the meeting.' → Tom said he ___ come to the meeting.", "couldn't",
            {"can't": "no_backshift", "doesn't can": "backshift_form", "wouldn't can": "backshift_form"},
            L("can't → couldn't.", "can't → couldn't.")),
        transform("rs04", "B1", "daily", REP, "'I love my new flat,' Anna said.",
                  both("Anna said that she loved her new flat."),
                  L("Present → past, and I/my → she/her.", "Présent → passé, et I/my → she/her."),
                  {"Anna said that I loved my new flat.": "pronoun_shift", "Anna said that she loves her new flat.": "no_backshift"}),
        gap("rs05", "B2", "work", "'I've already signed the contract.' → She said she ___ already ___ (sign) the contract.", ["had / signed", "had signed"],
            {"has / signed": "no_backshift", "had / sign": "backshift_form", "was / signed": "backshift_form"},
            L("Present perfect → past perfect: had signed.", "Present perfect → past perfect : had signed.")),
        transform("rs06", "B2", "work", REP, "'We didn't receive the invoice,' the client said.",
                  both("The client said that they hadn't received the invoice.", "The client said that they had not received the invoice.",
                       "The client said that they didn't receive the invoice.", "The client said that he hadn't received the invoice.", "The client said that she hadn't received the invoice."),
                  L("Past simple → past perfect (or stays past simple): hadn't received. We → they.", "Prétérit → past perfect (ou reste au prétérit) : hadn't received. We → they."),
                  {"The client said that we hadn't received the invoice.": "pronoun_shift", "The client said that they haven't received the invoice.": "backshift_form"}),
        mcq("rs07", "B2", "work", "'Il a dit qu'il viendrait.' In English: He said he ___ come.", "would",
            {"will": "concordance_transfer", "comes": "no_backshift", "would to": "backshift_form"},
            L("Il viendrait = would come.", "Il viendrait = would come.")),
        mcq("rs08", "B2", "work", "Text from Marc just now: 'Running late!' → Marc ___ he's running late.", "says",
            {"said": "unneeded_backshift", "tells": "say_tell", "is saying that": "unneeded_backshift"},
            L("A message you're passing on now: says + present, no backshift.", "Un message que l'on transmet tout de suite : says + présent, sans changement de temps.")),
        fix("rs09", "B2", "daily", "She told me that she is working when I called.",
            ["She told me that she was working when I called.", "She told me she was working when I called."],
            "no_backshift",
            L("Past report about a past moment: was working.", "Paroles rapportées au passé sur un moment passé : was working.")),
    ],
)


TIME_TRUE = unit(
    id="reported_time_place",
    name=L("Time words, place words and things still true", "Marqueurs de temps, de lieu et vérités toujours valables"),
    group="statements",
    levels=["B2", "C1"],
    timeline=None, scale=None,
    summary=L(
        "When you report later or somewhere else, words like today, tomorrow, here and this change. When what was said is still true, you can keep the original tense.",
        "Quand on rapporte plus tard ou ailleurs, des mots comme today, tomorrow, here et this changent. Quand l'information est toujours vraie, on peut garder le temps d'origine."),
    form={
        "affirmative": {"pattern": "today → that day · tomorrow → the next day · yesterday → the day before · next week → the following week · ago → before · here → there",
                        "examples": ["'I'll see you tomorrow.' → He said he would see me the next day."]},
        "negative": {"pattern": "(same changes)",
                     "examples": ["'I didn't work yesterday.' → She said she hadn't worked the day before."]},
        "question": {"pattern": "(same changes)",
                     "examples": ["'Are you free next week?' → He asked if I was free the following week."]},
    },
    formNote=L(
        "Only change time words if the time has changed: if you report on the same day, 'today' stays 'today'. Facts and things still true can keep their tense: He told me he lives in Lyon (he still does).",
        "On ne change les marqueurs de temps que si le moment a changé : si l'on rapporte le jour même, « today » reste « today ». Les faits et ce qui est toujours vrai peuvent garder leur temps : He told me he lives in Lyon (il y habite toujours)."),
    uses=[
        {"label": L("Reporting days later", "Rapporter quelques jours plus tard"), "example": "'I'm leaving tomorrow.' → She said she was leaving the next day."},
        {"label": L("Reporting from another place", "Rapporter depuis un autre lieu"), "example": "'I like it here.' → He said he liked it there."},
        {"label": L("Still true now", "Toujours vrai"), "example": "The teacher said the Earth goes round the Sun."},
    ],
    signalWords=["that day", "the next day", "the following week", "the day before", "the previous month", "before", "there"],
    frenchTip=L(
        "Same as French: demain → le lendemain (the next day), hier → la veille (the day before), la semaine prochaine → la semaine suivante (the following week), il y a deux jours → deux jours plus tôt (two days before).",
        "Comme en français : demain → le lendemain (the next day), hier → la veille (the day before), la semaine prochaine → la semaine suivante (the following week), il y a deux jours → deux jours plus tôt (two days before)."),
    commonMistakes=["time_words", "unneeded_backshift", "pronoun_shift"],
    flashcards={
        "starter": [
            card("tomorrow / yesterday in reported speech?", "tomorrow / yesterday au discours rapporté ?", "the next day / the day before"),
            card("'two days ago' in reported speech?", "« two days ago » au discours rapporté ?", "two days before"),
        ],
        "makeYourOwn": [
            L("Report a plan someone told you about last week, with 'the following...'.", "Rapportez un projet dont quelqu'un vous a parlé la semaine dernière, avec « the following... »."),
        ],
    },
    items=[
        mcq("rt01", "B2", "work", "(Last month) 'I'll finish it tomorrow.' → She said she would finish it ___.", "the next day",
            {"tomorrow": "time_words", "the day before": "time_words", "yesterday": "time_words"},
            L("Reported a month later: tomorrow → the next day.", "Rapporté un mois plus tard : tomorrow → the next day.")),
        mcq("rt02", "B2", "daily", "(Last year) 'I moved here two years ago.' → He said he had moved there two years ___.", "before",
            {"ago": "time_words", "after": "time_words", "later": "time_words"},
            L("ago → before.", "ago → before.")),
        gap("rt03", "B2", "work", "(In June) 'We're launching the product next week.' → They said they were launching it ___.", ["the following week", "the week after", "the next week"],
            {"next week": "time_words", "last week": "time_words", "the previous week": "time_words"},
            L("next week → the following week.", "next week → the following week.")),
        transform("rt04", "B2", "work", REP, "(Two weeks later) 'I saw the report yesterday,' my manager said.",
                  both("My manager said that she had seen the report the day before.", "My manager said that he had seen the report the day before.",
                       "My manager said that she had seen the report the previous day.", "My manager said that he had seen the report the previous day."),
                  L("Past simple → past perfect; yesterday → the day before.", "Prétérit → past perfect ; yesterday → the day before."),
                  {"My manager said that he had seen the report yesterday.": "time_words", "My manager said that she had seen the report yesterday.": "time_words"}),
        mcq("rt05", "C1", "daily", "'Water boils at 100°C,' the teacher said. → The teacher said water ___ at 100°C.", "boils",
            {"is boiling": "wrong_report", "will boil": "wrong_report", "would boil": "backshift_form"},
            L("A fact that is still true: you can keep the present (boiled is also possible).", "Un fait toujours vrai : on peut garder le présent (boiled est aussi possible).")),
        mcq("rt06", "C1", "work", "(Same day, an hour later) 'I'll call the client today.' → She said she would call the client ___.", "today",
            {"that day": "time_words", "the next day": "time_words", "yesterday": "time_words"},
            L("Same day, so 'today' doesn't change.", "C'est le même jour : « today » ne change pas.")),
        fix("rt07", "C1", "daily", "(A week later) He said he would come here the following day.",
            ["He said he would come there the following day.", "He said he would go there the following day."],
            "time_words",
            L("Reported from another place: here → there.", "Rapporté depuis un autre lieu : here → there.")),
        mcq("rt08", "C1", "work", "'Je pars demain', m'a-t-elle dit la semaine dernière. → She told me she was leaving ___.", "the next day",
            {"tomorrow": "time_words", "the day after tomorrow": "time_words", "the following week": "time_words"},
            L("Demain → le lendemain = the next day.", "Demain → le lendemain = the next day.")),
    ],
)


SAY_TELL = unit(
    id="say_tell",
    name=L("Say or tell?", "Say ou tell ?"),
    group="statements",
    levels=["A2", "B1"],
    timeline=None, scale=None,
    summary=L(
        "Tell is followed by the person you speak to (tell someone something); say is followed by the words or 'that' (say something, say to someone).",
        "Tell est suivi de la personne à qui l'on parle (tell someone something) ; say est suivi des paroles ou de « that » (say something, say to someone)."),
    form={
        "affirmative": {"pattern": "say (that)... / say something to someone · tell someone (that)... / tell someone something",
                        "examples": ["She said she was busy.", "She told me she was busy.", "He said hello to everyone."]},
        "negative": {"pattern": "didn't say... / didn't tell someone...",
                     "examples": ["He didn't tell anyone.", "She didn't say why."]},
        "question": {"pattern": "What did she say? / What did she tell you?",
                     "examples": ["What did the doctor tell you?"]},
    },
    formNote=L(
        "Fixed expressions with tell (no person needed): tell the truth, tell a lie, tell a story, tell a joke, tell the time, tell the difference. With say: say hello, say goodbye, say sorry, say yes/no, say a word.",
        "Expressions figées avec tell (sans personne) : tell the truth, tell a lie, tell a story, tell a joke, tell the time, tell the difference. Avec say : say hello, say goodbye, say sorry, say yes/no, say a word."),
    uses=[
        {"label": L("tell + person", "tell + personne"), "example": "Can you tell Paul the meeting's moved?"},
        {"label": L("say (that)", "say (that)"), "example": "The forecast says it'll rain."},
        {"label": L("say to + person", "say to + personne"), "example": "What did he say to you?"},
        {"label": L("Fixed expressions", "Expressions figées"), "example": "Tell me the truth. Say thank you."},
    ],
    signalWords=["me", "him", "her", "us", "them", "the team", "that"],
    frenchTip=L(
        "French 'dire' covers both. Ask yourself: is there a person right after the verb? Then use tell: Il m'a dit = He told me. Without a person: Il a dit que = He said that.",
        "« Dire » couvre les deux. Demandez-vous s'il y a une personne juste après le verbe : si oui, tell. Il m'a dit = He told me. Sans personne : Il a dit que = He said that."),
    commonMistakes=["say_tell", "dire_transfer"],
    flashcards={
        "starter": [
            card("'Il m'a dit que...' in English?", "« Il m'a dit que... » en anglais ?", "He told me that... (not 'He said me')"),
            card("say or tell: ___ the truth / ___ hello?", "say ou tell : ___ the truth / ___ hello ?", "tell the truth / say hello"),
        ],
        "makeYourOwn": [
            L("Write one sentence with 'told me' and one with 'said' about your day.", "Écrivez une phrase avec « told me » et une avec « said » sur votre journée."),
        ],
    },
    items=[
        mcq("st01", "A2", "work", "My manager ___ me that the meeting was cancelled.", "told",
            {"said": "say_tell", "spoke": "say_tell", "talked": "say_tell"},
            L("A person right after the verb (me): told.", "Une personne juste après le verbe (me) : told.")),
        mcq("st02", "A2", "daily", "She ___ she was hungry.", "said",
            {"told": "say_tell", "said me": "say_tell", "told that": "say_tell"},
            L("No person after the verb: said.", "Pas de personne après le verbe : said.")),
        fix("st03", "A2", "work", "He said me that he was leaving the company.",
            ["He told me that he was leaving the company.", "He told me he was leaving the company.", "He said that he was leaving the company.", "He said he was leaving the company."],
            "say_tell",
            L("Say doesn't take a person directly: told me, or just said.", "Say ne prend pas de personne directement : told me, ou simplement said.")),
        mcq("st04", "B1", "daily", "Children, always ___ the truth.", "tell",
            {"say": "say_tell", "speak": "say_tell", "talk": "say_tell"},
            L("Fixed expression: tell the truth.", "Expression figée : tell the truth.")),
        mcq("st05", "B1", "daily", "Don't forget to ___ goodbye to your grandmother.", "say",
            {"tell": "say_tell", "tell to": "say_tell", "speak": "say_tell"},
            L("Fixed expression: say goodbye.", "Expression figée : say goodbye.")),
        fix("st06", "B1", "work", "She told that the figures were wrong.",
            ["She said that the figures were wrong.", "She said the figures were wrong.", "She told us that the figures were wrong.", "She told me that the figures were wrong.",
             "She told us the figures were wrong.", "She told me the figures were wrong."],
            "say_tell",
            L("Tell needs a person: She told us that..., or She said that...", "Tell demande une personne : She told us that..., ou She said that...")),
        mcq("st07", "B1", "work", "'Qu'est-ce qu'il t'a dit ?' In English: What did he ___?", "tell you",
            {"say you": "say_tell", "tell": "say_tell", "say to": "say_tell"},
            L("Person after the verb: tell you (or 'say to you').", "Personne après le verbe : tell you (ou « say to you »).")),
    ],
)


QUESTIONS = unit(
    id="reported_questions",
    name=L("Reported questions: asked if, asked where", "Questions rapportées : asked if, asked where"),
    group="questions",
    levels=["B1", "B2"],
    timeline=None, scale=None,
    summary=L(
        "Reported questions use statement word order with no do/does/did and no question mark. Yes/no questions take if or whether; wh- questions keep their question word.",
        "Les questions rapportées gardent l'ordre de la phrase affirmative, sans do/does/did ni point d'interrogation. Les questions fermées prennent if ou whether ; les questions ouvertes gardent leur mot interrogatif."),
    form={
        "affirmative": {"pattern": "asked (+ person) + if / whether / wh-word + subject + verb",
                        "examples": ["'Are you free?' → She asked if I was free.", "'Where do you work?' → He asked me where I worked."]},
        "negative": {"pattern": "asked if + subject + negative verb",
                     "examples": ["'Don't you like it?' → She asked if I didn't like it."]},
        "question": {"pattern": "Indirect questions: Could you tell me where + subject + verb?",
                     "examples": ["Could you tell me where the station is?", "Do you know if he's in today?"]},
    },
    formNote=L(
        "The same order is used in polite indirect questions in the present: Do you know what time it starts? (not 'what time does it start'). Backshift applies after asked/wanted to know.",
        "Le même ordre s'emploie dans les questions indirectes polies au présent : Do you know what time it starts? (et non « what time does it start »). Après asked/wanted to know, on applique la concordance des temps."),
    uses=[
        {"label": L("Yes/no questions: if / whether", "Questions fermées : if / whether"), "example": "He asked whether the price included VAT."},
        {"label": L("Wh- questions", "Questions ouvertes"), "example": "She wanted to know why we had changed suppliers."},
        {"label": L("Polite indirect questions", "Questions indirectes polies"), "example": "Could you tell me how much it costs?"},
    ],
    signalWords=["asked", "wanted to know", "wondered", "enquired", "Could you tell me", "Do you know"],
    frenchTip=L(
        "Like French: Il m'a demandé où j'habitais (not 'où habitais-je'). Si = if/whether: Elle m'a demandé si j'étais libre = She asked me if I was free.",
        "Comme en français : Il m'a demandé où j'habitais (et non « où habitais-je »). Si = if/whether : Elle m'a demandé si j'étais libre = She asked me if I was free."),
    commonMistakes=["question_order", "if_whether", "no_backshift", "dire_transfer"],
    flashcards={
        "starter": [
            card("'Where do you live?' → He asked...", "« Where do you live? » → He asked...", "He asked where I lived."),
            card("'Are you coming?' → She asked...", "« Are you coming? » → She asked...", "She asked if / whether I was coming."),
            card("Polite: where / the station / is?", "Poli : where / the station / is ?", "Could you tell me where the station is?"),
        ],
        "makeYourOwn": [
            L("Report two questions you were asked in a job interview or at the doctor's.", "Rapportez deux questions qu'on vous a posées lors d'un entretien ou chez le médecin."),
        ],
    },
    items=[
        mcq("rq01", "B1", "work", "'Where do you work?' → She asked me where ___.", "I worked",
            {"did I work": "question_order", "do I work": "question_order", "I work?": "no_backshift"},
            L("Statement order, no 'did': where I worked.", "Ordre affirmatif, sans « did » : where I worked.")),
        mcq("rq02", "B1", "daily", "'Are you hungry?' → My mum asked ___ I was hungry.", "if",
            {"that": "if_whether", "was": "question_order", "what": "if_whether"},
            L("Yes/no question: if (or whether).", "Question fermée : if (ou whether).")),
        transform("rq03", "B1", "work", REP, "'What time does the train leave?' he asked.",
                  ["He asked what time the train left.", "He asked what time the train leaves."],
                  L("Statement order, no 'does': what time the train left.", "Ordre affirmatif, sans « does » : what time the train left."),
                  {"He asked what time did the train leave.": "question_order", "He asked what time does the train leave.": "question_order"}),
        fix("rq04", "B1", "work", "She asked me where was the meeting room.",
            ["She asked me where the meeting room was."],
            "question_order",
            L("Subject before verb: where the meeting room was.", "Sujet avant le verbe : where the meeting room was.")),
        transform("rq05", "B2", "work", REP, "'Have you finished the report?' my boss asked me.",
                  ["My boss asked me if I had finished the report.", "My boss asked me whether I had finished the report."],
                  L("if / whether + statement order + past perfect.", "if / whether + ordre affirmatif + past perfect."),
                  {"My boss asked me had I finished the report.": "if_whether", "My boss asked me that I had finished the report.": "if_whether"}),
        mcq("rq06", "B2", "daily", "Could you tell me how much ___?", "this costs",
            {"does this cost": "question_order", "costs this": "question_order", "this cost": "question_order"},
            L("Polite indirect question: statement order, this costs.", "Question indirecte polie : ordre affirmatif, this costs.")),
        gap("rq07", "B2", "work", "'Why did you change suppliers?' → The auditor wanted to know why we ___ (change) suppliers.", ["had changed", "changed"],
            {"did change": "question_order", "did we change": "question_order", "have changed": "no_backshift"},
            L("Statement order and past → past perfect: had changed (changed is also heard).", "Ordre affirmatif et prétérit → past perfect : had changed (changed s'entend aussi).")),
        mcq("rq08", "B2", "daily", "'Il m'a demandé si je parlais allemand.' In English: He asked me ___ German.", "if I spoke",
            {"did I speak": "question_order", "that I spoke": "if_whether", "if I speak?": "question_order"},
            L("Si = if, statement order.", "Si = if, ordre affirmatif.")),
    ],
)


COMMANDS = unit(
    id="reported_commands",
    name=L("Reported orders and requests: told me to, asked me not to", "Ordres et demandes rapportés : told me to, asked me not to"),
    group="questions",
    levels=["B1", "B2"],
    timeline=None, scale=None,
    summary=L(
        "Report imperatives and requests with tell / ask + person + (not) to + base verb.",
        "On rapporte les impératifs et les demandes avec tell / ask + personne + (not) to + base verbale."),
    form={
        "affirmative": {"pattern": "told / asked + person + to + base verb",
                        "examples": ["'Wait here.' → He told me to wait there.", "'Could you help me?' → She asked me to help her."]},
        "negative": {"pattern": "told / asked + person + not to + base verb",
                     "examples": ["'Don't touch it!' → She told us not to touch it."]},
        "question": {"pattern": "What did he tell you to do?",
                     "examples": ["What did they ask you to bring?"]},
    },
    formNote=L(
        "No tense change here: the to-infinitive does the job. 'Not' goes before 'to'. Say can't be used this way: not 'He said me to wait'.",
        "Pas de changement de temps ici : l'infinitif suffit. « Not » se place avant « to ». On ne peut pas employer say ainsi : pas de « He said me to wait »."),
    uses=[
        {"label": L("Orders (tell)", "Ordres (tell)"), "example": "The doctor told me to rest."},
        {"label": L("Requests (ask)", "Demandes (ask)"), "example": "The client asked us to send a quote."},
        {"label": L("Negative orders", "Ordres négatifs"), "example": "They told us not to park there."},
    ],
    signalWords=["told", "asked", "ordered", "begged", "not to"],
    frenchTip=L(
        "Dire à quelqu'un de faire = tell someone to do. Demander à quelqu'un de faire = ask someone to do. Il m'a dit de ne pas venir = He told me not to come.",
        "Dire à quelqu'un de faire = tell someone to do. Demander à quelqu'un de faire = ask someone to do. Il m'a dit de ne pas venir = He told me not to come."),
    commonMistakes=["command_to", "command_that", "say_tell", "dire_transfer"],
    flashcards={
        "starter": [
            card("'Don't be late!' → He told us...", "« Don't be late! » → He told us...", "He told us not to be late."),
            card("'Il m'a dit d'attendre' in English?", "« Il m'a dit d'attendre » en anglais ?", "He told me to wait."),
        ],
        "makeYourOwn": [
            L("Report two instructions you were given at work or school this week.", "Rapportez deux consignes que vous avez reçues au travail ou en cours cette semaine."),
        ],
    },
    items=[
        mcq("rc01", "B1", "work", "'Please close the door.' → She asked me ___ the door.", "to close",
            {"close": "command_to", "closing": "command_to", "that I close": "command_that"},
            L("ask + person + to + base verb.", "ask + personne + to + base verbale.")),
        gap("rc02", "B1", "daily", "'Don't touch the oven!' → My dad told me ___ (touch) the oven.", ["not to touch"],
            {"to not touch": "command_to", "don't touch": "command_that", "not touch": "command_to"},
            L("Negative: not to + base verb.", "Négation : not to + base verbale.")),
        fix("rc03", "B1", "work", "The manager said me to wait outside.",
            ["The manager told me to wait outside.", "The manager asked me to wait outside."],
            "command_that",
            L("Orders: told me to (not 'said me to').", "Ordres : told me to (et non « said me to »).")),
        transform("rc04", "B1", "work", REP, "'Send me the file, please,' Paul said to me.",
                  ["Paul asked me to send him the file.", "Paul told me to send him the file."],
                  L("asked me to + base verb; me → him.", "asked me to + base verbale ; me → him."),
                  {"Paul asked me to send me the file.": "pronoun_shift", "Paul said me to send him the file.": "command_that"}),
        mcq("rc05", "B2", "work", "'Il nous a demandé de ne pas utiliser nos téléphones.' In English: He asked us ___ our phones.", "not to use",
            {"to don't use": "command_to", "that we don't use": "command_that", "to not using": "command_to"},
            L("Demander de ne pas = ask + not to.", "Demander de ne pas = ask + not to.")),
        transform("rc06", "B2", "daily", REP, "'Don't forget your passport,' my wife said to me.",
                  ["My wife told me not to forget my passport.", "My wife reminded me not to forget my passport.", "My wife reminded me to take my passport."],
                  L("told me not to + base verb; your → my.", "told me not to + base verbale ; your → my."),
                  {"My wife told me don't forget my passport.": "command_that", "My wife told me to not forget your passport.": "pronoun_shift"}),
        fix("rc07", "B2", "work", "She asked me don't call her after 8 pm.",
            ["She asked me not to call her after 8 pm.", "She told me not to call her after 8 pm."],
            "command_that",
            L("Reported negative request: asked me not to call.", "Demande négative rapportée : asked me not to call.")),
    ],
)


VERBS = unit(
    id="reporting_verbs",
    name=L("Reporting verbs: suggest, advise, deny, apologise for...", "Verbes introducteurs : suggest, advise, deny, apologise for..."),
    group="questions",
    levels=["B2", "C1"],
    timeline=None, scale=None,
    summary=L(
        "Instead of said, use a verb that shows the speaker's intention, with its own pattern: to-infinitive, person + to, -ing, or preposition + -ing.",
        "Au lieu de said, on emploie un verbe qui exprime l'intention de celui qui parle, avec sa propre construction : infinitif, personne + to, -ing, ou préposition + -ing."),
    form={
        "affirmative": {"pattern": "agree/offer/promise/refuse + to · advise/remind/warn/invite + person + to · deny/admit/suggest/recommend + -ing · apologise for / insist on + -ing",
                        "examples": ["He offered to drive me.", "She advised me to wait.", "He denied taking the money.", "She apologised for being late."]},
        "negative": {"pattern": "refuse to · warn + person + not to · deny + -ing",
                     "examples": ["They refused to pay.", "She warned us not to sign."]},
        "question": {"pattern": "What did he suggest / recommend doing?",
                     "examples": ["What did the lawyer advise you to do?"]},
    },
    formNote=L(
        "Suggest never takes person + to: He suggested going / that we go / that we should go. Accuse someone OF -ing, blame someone FOR -ing, congratulate someone ON -ing.",
        "Suggest ne prend jamais personne + to : He suggested going / that we go / that we should go. Accuse someone OF -ing, blame someone FOR -ing, congratulate someone ON -ing."),
    uses=[
        {"label": L("Offers and promises", "Offres et promesses"), "example": "'I'll help.' → He offered to help."},
        {"label": L("Advice and warnings", "Conseils et avertissements"), "example": "'Don't sign it.' → She warned me not to sign it."},
        {"label": L("Suggestions", "Suggestions"), "example": "'Let's take a break.' → He suggested taking a break."},
        {"label": L("Denials and admissions", "Dénégations et aveux"), "example": "'I didn't do it.' → She denied doing it."},
        {"label": L("Apologies and accusations", "Excuses et accusations"), "example": "'Sorry I'm late.' → He apologised for being late."},
    ],
    signalWords=["offered", "promised", "refused", "advised", "warned", "reminded", "suggested", "denied", "admitted", "apologised", "insisted"],
    frenchTip=L(
        "Careful with suggérer: Il m'a suggéré de partir = He suggested (that) I leave / should leave, never 'suggested me to leave'. Nier avoir fait = deny doing. S'excuser d'être en retard = apologise for being late.",
        "Attention à suggérer : Il m'a suggéré de partir = He suggested (that) I leave / should leave, jamais « suggested me to leave ». Nier avoir fait = deny doing. S'excuser d'être en retard = apologise for being late."),
    commonMistakes=["reporting_verb_pattern", "suggest_pattern", "command_to"],
    flashcards={
        "starter": [
            card("'Let's go!' → She suggested...", "« Let's go! » → She suggested...", "She suggested going. / She suggested that we go."),
            card("deny / admit + ?", "deny / admit + ?", "-ing: He denied taking it."),
            card("advise / warn + ?", "advise / warn + ?", "person + to: She advised me to wait."),
        ],
        "makeYourOwn": [
            L("Report a meeting in three sentences using three different reporting verbs.", "Rapportez une réunion en trois phrases avec trois verbes introducteurs différents."),
        ],
    },
    items=[
        mcq("rv01", "B2", "work", "'I'll drive you to the station.' → He offered ___ me to the station.", "to drive",
            {"driving": "reporting_verb_pattern", "me to drive": "reporting_verb_pattern", "that he drive": "reporting_verb_pattern"},
            L("offer + to-infinitive.", "offer + infinitif.")),
        fix("rv02", "B2", "work", "My colleague suggested me to take a day off.",
            ["My colleague suggested that I take a day off.", "My colleague suggested that I should take a day off.", "My colleague suggested taking a day off.", "My colleague suggested I take a day off.", "My colleague suggested I should take a day off."],
            "suggest_pattern",
            L("Suggest + that + subject + (should) base verb, or suggest + -ing.", "Suggest + that + sujet + (should) base verbale, ou suggest + -ing.")),
        gap("rv03", "B2", "daily", "'I didn't break the window!' → The boy denied ___ (break) the window.", ["breaking", "having broken"],
            {"to break": "reporting_verb_pattern", "that he broke": "reporting_verb_pattern", "break": "reporting_verb_pattern"},
            L("deny + -ing.", "deny + -ing.")),
        mcq("rv04", "B2", "work", "'You should get a lawyer.' → She ___ me to get a lawyer.", "advised",
            {"suggested": "suggest_pattern", "said": "command_that", "recommended": "reporting_verb_pattern"},
            L("advise + person + to.", "advise + personne + to.")),
        gap("rv05", "C1", "work", "'Sorry I didn't call back.' → He apologised ___ (not / call) back.", ["for not calling", "for not having called"],
            {"to not call": "reporting_verb_pattern", "for not call": "reporting_verb_pattern", "not to call": "reporting_verb_pattern"},
            L("apologise for + -ing (negative: for not -ing).", "apologise for + -ing (négation : for not -ing).")),
        transform("rv06", "C1", "work", L("Report with 'refused'.", "Rapportez avec « refused »."), "'I won't sign this contract,' the supplier said.",
                  ["The supplier refused to sign the contract.", "The supplier refused to sign that contract."],
                  L("refuse + to-infinitive.", "refuse + infinitif."),
                  {"The supplier refused signing the contract.": "reporting_verb_pattern", "The supplier refused that he would sign the contract.": "reporting_verb_pattern"}),
        mcq("rv07", "C1", "work", "'You stole my idea!' → She accused him ___ her idea.", "of stealing",
            {"for stealing": "reporting_verb_pattern", "to steal": "reporting_verb_pattern", "that he stole": "reporting_verb_pattern"},
            L("accuse someone of + -ing.", "accuse someone of + -ing.")),
        transform("rv08", "C1", "daily", L("Report with 'warned'.", "Rapportez avec « warned »."), "'Don't walk home alone,' my friend said to me.",
                  ["My friend warned me not to walk home alone."],
                  L("warn + person + not to.", "warn + personne + not to."),
                  {"My friend warned me to not walk home alone.": "command_to", "My friend warned me not walking home alone.": "reporting_verb_pattern"}),
    ],
)

UNITS = [BACKSHIFT, TIME_TRUE, SAY_TELL, QUESTIONS, COMMANDS, VERBS]
