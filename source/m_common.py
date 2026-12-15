"""Mistake library and helpers for the modal verbs content bank."""
from common import L


def unit(**kw):
    return kw


def card(front_en, front_fr, back):
    return {"front": L(front_en, front_fr), "back": back}


def scale(kind, points):
    """A 0-100 scale for a diagram: kind = certainty | obligation | ability | politeness.
    points: [(word, value)]"""
    return {"kind": kind, "points": [{"word": w, "value": v} for w, v in points]}


MISTAKES = {
    # ---------- general / form ----------
    "wrong_modal": L(
        "This modal doesn't fit the meaning here. Ask yourself what you want to express: ability, permission, obligation, advice, possibility or a deduction?",
        "Ce modal ne correspond pas au sens ici. Demandez-vous ce que vous voulez exprimer : capacité, permission, obligation, conseil, possibilité ou déduction ?"),
    "modal_plus_to": L(
        "After can, could, must, should, may, might, will and would, use the base verb with no 'to': I can swim, you should call. (Have to, need to, ought to and be able to are different: they keep 'to'.)",
        "Après can, could, must, should, may, might, will et would, on emploie la base verbale sans « to » : I can swim, you should call. (Have to, need to, ought to et be able to sont différents : ils gardent « to ».)"),
    "modal_plus_s": L(
        "Modals never change with he, she or it, and the verb after them takes no -s: she can drive, he must leave (not 'she cans', 'he must leaves').",
        "Les modaux ne changent jamais avec he, she ou it, et le verbe qui suit ne prend pas de -s : she can drive, he must leave (et non « she cans », « he must leaves »)."),
    "modal_plus_form": L(
        "After a modal, the verb stays in the base form: no -ing and no past form. She could go (not 'could went'), you should try (not 'should trying').",
        "Après un modal, le verbe reste à la base verbale : pas de -ing ni de forme passée. She could go (et non « could went »), you should try (et non « should trying »)."),
    "modal_with_do": L(
        "Modals make their own questions and negatives, without do/does/did: Can you help? I can't come. (not 'Do you can...?', 'I don't can').",
        "Les modaux forment seuls leurs questions et négations, sans do/does/did : Can you help? I can't come. (et non « Do you can...? », « I don't can »)."),
    "double_modal": L(
        "You can't put two modals together (will can, must can, might can). Use a replacement form for the second one: I'll be able to come, you'll have to wait.",
        "On ne peut pas mettre deux modaux à la suite (will can, must can, might can). On utilise une forme de remplacement pour le second : I'll be able to come, you'll have to wait."),
    "modal_question_order": L(
        "In questions, the modal comes before the subject: Can you..., Should I..., Could we..., Would you...",
        "Dans une question, le modal se place avant le sujet : Can you..., Should I..., Could we..., Would you..."),
    "of_for_have": L(
        "In speech, 'should've', 'could've' and 'must've' sound like 'should of', but the word is HAVE: should have, could have, must have.",
        "À l'oral, « should've », « could've » et « must've » ressemblent à « should of », mais le mot est HAVE : should have, could have, must have."),

    # ---------- ability ----------
    "past_of_can": L(
        "The past of can (ability) is could or was/were able to: When I was ten, I could swim. Don't use can for the past.",
        "Le passé de can (capacité) est could ou was/were able to : When I was ten, I could swim. N'utilisez pas can pour le passé."),
    "could_single_success": L(
        "For one specific success in the past, use managed to or was/were able to, not could: I managed to fix it, she was able to get a ticket. Could is for general ability (I could read at four). Couldn't is fine for both.",
        "Pour une réussite ponctuelle dans le passé, on utilise managed to ou was/were able to, pas could : I managed to fix it, she was able to get a ticket. Could s'emploie pour une capacité générale (I could read at four). Couldn't convient dans les deux cas."),
    "be_able_form": L(
        "Be able to changes like BE and keeps 'to': I am able to, she was able to, I'll be able to, I've been able to. Use it where can has no form (future, perfect, after another verb).",
        "Be able to se conjugue comme BE et garde « to » : I am able to, she was able to, I'll be able to, I've been able to. On l'emploie là où can n'a pas de forme (futur, present perfect, après un autre verbe)."),
    "allowed_form": L(
        "To talk about rules and permission, use be allowed to: I'm (not) allowed to, we were allowed to, you'll be allowed to. Keep 'allowed' with -ed and keep 'to'.",
        "Pour parler de règles et de permission, on utilise be allowed to : I'm (not) allowed to, we were allowed to, you'll be allowed to. Gardez le -ed de « allowed » et le « to »."),

    # ---------- requests, offers, permission ----------
    "may_you": L(
        "May is used to ask permission with I or we (May I come in?), not to ask someone to do something. For requests, use Can you / Could you / Would you...?",
        "May sert à demander la permission avec I ou we (May I come in?), pas à demander à quelqu'un de faire quelque chose. Pour une demande, on utilise Can you / Could you / Would you...?"),
    "would_mind_ing": L(
        "Mind is followed by the -ing form: Would you mind opening the window? Do you mind waiting?",
        "Mind est suivi de la forme en -ing : Would you mind opening the window? Do you mind waiting?"),
    "mind_answer": L(
        "'Would you mind...?' means 'Is it a problem for you?', so to say yes politely, you answer No: 'Would you mind waiting?' 'No, not at all.'",
        "« Would you mind...? » signifie « Est-ce que ça vous dérange ? » : pour accepter poliment, on répond donc No : « Would you mind waiting? » « No, not at all. »"),
    "shall_offer": L(
        "To offer to do something or make a suggestion, use Shall I / Shall we...? (or Can I / Should I), not 'Do I...?': Shall I open the window? Shall we start?",
        "Pour proposer de faire quelque chose ou faire une suggestion, on utilise Shall I / Shall we...? (ou Can I / Should I), pas « Do I...? » : Shall I open the window? Shall we start?"),
    "too_direct": L(
        "This is grammatically possible but sounds too direct or even rude. With people you don't know well, or at work, soften it: Could you..., Would you..., Could I..., I was wondering if...",
        "C'est grammaticalement possible mais trop direct, voire impoli. Avec des inconnus ou au travail, adoucissez : Could you..., Would you..., Could I..., I was wondering if..."),

    # ---------- obligation ----------
    "mustnt_vs_dont_have_to": L(
        "Mustn't means 'it is forbidden' (don't do it). Don't have to means 'it isn't necessary' (you can if you want). You don't have to come = you're free to choose. You mustn't come = you are not allowed to.",
        "Mustn't signifie « c'est interdit » (ne le faites pas). Don't have to signifie « ce n'est pas nécessaire » (vous pouvez si vous voulez). You don't have to come = vous êtes libre. You mustn't come = vous n'avez pas le droit de venir."),
    "dont_have_to_for_ban": L(
        "For something forbidden, use mustn't or can't / aren't allowed to, not don't have to: You mustn't smoke here.",
        "Pour une interdiction, on utilise mustn't ou can't / aren't allowed to, pas don't have to : You mustn't smoke here."),
    "must_past": L(
        "Must has no past form. For a past obligation, use had to: I had to work late yesterday (not 'I must work' or 'I musted').",
        "Must n'a pas de forme passée. Pour une obligation passée, on utilise had to : I had to work late yesterday (et non « I must work » ou « I musted »)."),
    "have_to_form": L(
        "Have to is an ordinary verb: she has to, does she have to?, he doesn't have to, we had to, did you have to? Use do/does/did for questions and negatives.",
        "Have to se conjugue comme un verbe ordinaire : she has to, does she have to?, he doesn't have to, we had to, did you have to? On utilise do/does/did pour les questions et négations."),
    "must_vs_have_to": L(
        "Both express obligation. Must often shows the speaker's own feeling or a written rule (I must call my mum, Passengers must wear seat belts). Have to often shows an outside obligation (I have to wear a uniform at work). In questions about obligations, have to is more natural: Do I have to sign?",
        "Les deux expriment l'obligation. Must traduit souvent l'avis de celui qui parle ou une règle écrite (I must call my mum, Passengers must wear seat belts). Have to traduit souvent une obligation extérieure (I have to wear a uniform at work). Pour poser une question sur une obligation, have to est plus naturel : Do I have to sign?"),

    # ---------- advice ----------
    "advice_too_strong": L(
        "Must and have to are very strong. For advice or an opinion, use should, ought to or had better: You should take a break.",
        "Must et have to sont très forts. Pour un conseil ou une opinion, on utilise should, ought to ou had better : You should take a break."),
    "rule_too_weak": L(
        "Should is only advice. For a law, a rule or something really necessary, use must, have to or mustn't: You must have a visa to enter.",
        "Should n'est qu'un conseil. Pour une loi, une règle ou une vraie nécessité, on utilise must, have to ou mustn't : You must have a visa to enter."),
    "ought_to_form": L(
        "Ought keeps 'to': you ought to rest. The negative is ought not to (rare); in everyday English, shouldn't is more common.",
        "Ought garde « to » : you ought to rest. La négation est ought not to (rare) ; en anglais courant, on préfère shouldn't."),
    "had_better_form": L(
        "Had better ('d better) is followed by the base verb without 'to', and the negative is had better not: You'd better leave now. You'd better not be late. It refers to now or the future, not the past.",
        "Had better ('d better) est suivi de la base verbale sans « to », et la négation est had better not : You'd better leave now. You'd better not be late. Il concerne le présent ou le futur, pas le passé."),

    # ---------- need ----------
    "need_form": L(
        "Need is usually an ordinary verb: she needs to go, she doesn't need to go, do I need to...? The modal form needn't (with no 'to') exists only in the negative: You needn't worry.",
        "Need est généralement un verbe ordinaire : she needs to go, she doesn't need to go, do I need to...? La forme modale needn't (sans « to ») n'existe qu'à la négation : You needn't worry."),
    "neednt_have_vs_didnt_need": L(
        "Needn't have + past participle = you did it, but it wasn't necessary: I needn't have taken a taxi (I took one; it was a waste). Didn't need to = it wasn't necessary, and usually you didn't do it: I didn't need to take a taxi (so I walked).",
        "Needn't have + participe passé = vous l'avez fait, mais ce n'était pas nécessaire : I needn't have taken a taxi (j'en ai pris un pour rien). Didn't need to = ce n'était pas nécessaire, et en général vous ne l'avez pas fait : I didn't need to take a taxi (donc j'ai marché)."),

    # ---------- possibility ----------
    "too_certain": L(
        "Will, is and are present things as certain. If you aren't sure, use may, might or could: It might rain this afternoon.",
        "Will, is et are présentent les choses comme certaines. Si vous n'êtes pas sûr, utilisez may, might ou could : It might rain this afternoon."),
    "can_for_chance": L(
        "Can is for general possibility (It can be cold in March = it sometimes is). For a particular future possibility, use may, might or could: It could be cold tomorrow.",
        "Can exprime une possibilité générale (It can be cold in March = c'est parfois le cas). Pour une possibilité précise dans le futur, on utilise may, might ou could : It could be cold tomorrow."),
    "might_not_vs_cant": L(
        "Might not / may not = maybe not (it's possible that it isn't). Can't = it's impossible, I'm sure it isn't. 'He might not be at home' is very different from 'He can't be at home'.",
        "Might not / may not = peut-être pas (il est possible que non). Can't = c'est impossible, je suis sûr que non. « He might not be at home » est très différent de « He can't be at home »."),

    # ---------- deduction ----------
    "mustnt_deduction": L(
        "The opposite of must (= I'm sure it's true) is can't (= I'm sure it isn't true), not mustn't: He can't be serious! Mustn't is only for prohibition.",
        "Le contraire de must (= je suis sûr que c'est vrai) est can't (= je suis sûr que ce n'est pas vrai), et non mustn't : He can't be serious! Mustn't ne sert qu'à interdire."),
    "deduction_continuous": L(
        "For a deduction about an action in progress now, use modal + be + -ing: She must be working from home. They might be having lunch.",
        "Pour une déduction sur une action en cours, on utilise modal + be + -ing : She must be working from home. They might be having lunch."),
    "past_deduction_form": L(
        "For a deduction about the past, use modal + have + past participle: He must have forgotten. She can't have seen it. They might have left. Don't use the modal + base verb, and don't use the past simple after have.",
        "Pour une déduction sur le passé, on utilise modal + have + participe passé : He must have forgotten. She can't have seen it. They might have left. N'employez ni le modal + base verbale, ni le prétérit après have."),
    "deduction_participle": L(
        "After 'have', use the past participle (3rd column), not the past simple: must have gone (not 'went'), should have written (not 'wrote'), could have taken (not 'took').",
        "Après « have », on utilise le participe passé (3e colonne), pas le prétérit : must have gone (et non « went »), should have written (et non « wrote »), could have taken (et non « took »)."),
    "certainty_mismatch": L(
        "Choose the modal that matches how sure you are: must = I'm sure it's true; may/might/could = it's possible; can't/couldn't = I'm sure it's not true.",
        "Choisissez le modal selon votre degré de certitude : must = je suis sûr que c'est vrai ; may/might/could = c'est possible ; can't/couldn't = je suis sûr que ce n'est pas vrai."),

    # ---------- past modals ----------
    "should_have_needed": L(
        "To talk about a past mistake or regret (it didn't happen, but it was a good idea), use should have + past participle: I should have saved the file. You shouldn't have said that.",
        "Pour parler d'une erreur ou d'un regret passé (ce n'est pas arrivé, mais c'était une bonne idée), on utilise should have + participe passé : I should have saved the file. You shouldn't have said that."),
    "could_have_needed": L(
        "For a past possibility that didn't happen (a chance you missed, or a danger you avoided), use could have + past participle: You could have asked me! Someone could have been hurt.",
        "Pour une possibilité passée qui ne s'est pas réalisée (une occasion manquée, un danger évité), on utilise could have + participe passé : You could have asked me! Someone could have been hurt."),
    "would_have_needed": L(
        "For what you would have done in a different past situation, use would have + past participle: I would have called, but I didn't have your number.",
        "Pour ce que vous auriez fait dans une situation passée différente, on utilise would have + participe passé : I would have called, but I didn't have your number."),

    # ---------- French transfer ----------
    "devoir_transfer": L(
        "French 'devoir' covers several English modals. Je dois = I must / I have to (obligation). Tu devrais = you should (advice). Il doit être malade = he must be ill (deduction). Il a dû partir = he had to leave OR he must have left. J'aurais dû = I should have.",
        "« Devoir » en français couvre plusieurs modaux anglais. Je dois = I must / I have to (obligation). Tu devrais = you should (conseil). Il doit être malade = he must be ill (déduction). Il a dû partir = he had to leave OU he must have left. J'aurais dû = I should have."),
    "pouvoir_transfer": L(
        "French 'pouvoir' covers several English forms. Je peux = I can. J'ai pu = I was able to / I managed to. Je pourrais = I could. J'aurais pu = I could have. Il se peut que / il peut... = he may / he might.",
        "« Pouvoir » en français couvre plusieurs formes anglaises. Je peux = I can. J'ai pu = I was able to / I managed to. Je pourrais = I could. J'aurais pu = I could have. Il se peut que / il peut... = he may / he might."),
}
