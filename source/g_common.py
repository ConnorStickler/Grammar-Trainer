"""Mistake library for the gerunds and infinitives content bank."""
from common import L

MISTAKES = {
    "wrong_verb_form": L(
        "Check what comes before the gap: some verbs take -ing, some take to + verb, some take an object + to, and after a preposition you always use -ing.",
        "Regardez ce qui précède : certains verbes sont suivis de -ing, d'autres de to + verbe, d'autres d'un complément + to, et après une préposition on emploie toujours -ing."),
    "ing_after_verb": L(
        "Some verbs are followed by -ing, not to: enjoy, finish, avoid, mind, keep, consider, suggest, practise, miss, imagine, risk, can't stand, can't help, give up, carry on. I enjoy working here (not 'enjoy to work').",
        "Certains verbes sont suivis de -ing, pas de to : enjoy, finish, avoid, mind, keep, consider, suggest, practise, miss, imagine, risk, can't stand, can't help, give up, carry on. I enjoy working here (et non « enjoy to work »)."),
    "to_after_verb": L(
        "Some verbs are followed by to + base verb, not -ing: want, decide, hope, plan, agree, refuse, manage, promise, afford, offer, expect, learn, seem, need, would like. We decided to wait (not 'decided waiting').",
        "Certains verbes sont suivis de to + base verbale, pas de -ing : want, decide, hope, plan, agree, refuse, manage, promise, afford, offer, expect, learn, seem, need, would like. We decided to wait (et non « decided waiting »)."),
    "to_form": L(
        "After to, use the base verb with no -s, -ed or -ing: She wants to leave (not 'to leaves', 'to left' or 'to leaving'). The negative is not to: I decided not to go.",
        "Après to, on emploie la base verbale, sans -s, -ed ni -ing : She wants to leave (et non « to leaves », « to left » ou « to leaving »). La négation est not to : I decided not to go."),
    "object_to": L(
        "Want, ask, tell, expect, allow, advise, remind, invite, encourage, help and would like take object + to + verb: I want you to come (not 'I want that you come' or 'I want you come').",
        "Want, ask, tell, expect, allow, advise, remind, invite, encourage, help et would like se construisent avec complément + to + verbe : I want you to come (et non « I want that you come » ou « I want you come »)."),
    "make_let_base": L(
        "Make and let take object + base verb, with no to: They made us wait. She let me leave early. (In the passive, make takes to: We were made to wait.)",
        "Make et let se construisent avec complément + base verbale, sans to : They made us wait. She let me leave early. (Au passif, make prend to : We were made to wait.)"),
    "suggest_object": L(
        "Suggest and recommend don't take a person + to: not 'He suggested me to call'. Use suggest + -ing (He suggested calling) or suggest (that) + subject + verb (He suggested (that) I call).",
        "Suggest et recommend ne se construisent pas avec personne + to : pas de « He suggested me to call ». On dit suggest + -ing (He suggested calling) ou suggest (that) + sujet + verbe (He suggested (that) I call)."),
    "stop_meaning": L(
        "Stop + -ing = no longer do it: I stopped smoking. Stop + to = stop one activity in order to do another: I stopped to smoke (I stopped walking so I could smoke).",
        "Stop + -ing = arrêter de faire : I stopped smoking. Stop + to = s'arrêter pour faire autre chose : I stopped to smoke (je me suis arrêté pour fumer)."),
    "remember_forget": L(
        "Remember / forget + to = a task you have to do (first remember, then do it): Remember to lock the door. Remember / forget + -ing = a memory of something done before: I remember locking the door. I'll never forget meeting her.",
        "Remember / forget + to = une chose à faire (on s'en souvient, puis on la fait) : Remember to lock the door. Remember / forget + -ing = le souvenir d'une chose déjà faite : I remember locking the door. I'll never forget meeting her."),
    "try_meaning": L(
        "Try + to = make an effort (it's difficult): I tried to open the window, but it was stuck. Try + -ing = do it as an experiment to see if it helps: Try restarting your computer.",
        "Try + to = faire un effort (c'est difficile) : I tried to open the window, but it was stuck. Try + -ing = essayer comme solution, pour voir si ça marche : Try restarting your computer."),
    "regret_meaning": L(
        "Regret + -ing = be sorry about something you did: I regret saying that. Regret + to = formal way to give bad news: We regret to inform you that...",
        "Regret + -ing = regretter ce qu'on a fait : I regret saying that. Regret + to = formule soutenue pour annoncer une mauvaise nouvelle : We regret to inform you that..."),
    "would_like_to": L(
        "Like, love, hate and prefer can take -ing or to with little difference (I like swimming / to swim). But would like, would love, would hate and would prefer always take to: I'd like to book a table (not 'I'd like booking').",
        "Like, love, hate et prefer peuvent être suivis de -ing ou de to sans grande différence (I like swimming / to swim). Mais would like, would love, would hate et would prefer sont toujours suivis de to : I'd like to book a table (et non « I'd like booking »)."),
    "preposition_ing": L(
        "After a preposition (in, on, at, of, for, about, without, before, after, instead of, by...), use -ing: I'm interested in learning, thanks for coming, before leaving, without saying goodbye.",
        "Après une préposition (in, on, at, of, for, about, without, before, after, instead of, by...), on emploie -ing : I'm interested in learning, thanks for coming, before leaving, without saying goodbye."),
    "to_preposition": L(
        "In some expressions, to is a preposition, not part of the infinitive, so it is followed by -ing: look forward to, be used to, get used to, object to, when it comes to. I look forward to hearing from you (not 'to hear').",
        "Dans certaines expressions, to est une préposition et non la marque de l'infinitif ; il est donc suivi de -ing : look forward to, be used to, get used to, object to, when it comes to. I look forward to hearing from you (et non « to hear »)."),
    "purpose_to": L(
        "To say why you do something, use to + base verb (or in order to): I came to see you. She called to ask about the meeting. Not 'for see' or 'for to see'.",
        "Pour dire pourquoi on fait quelque chose, on emploie to + base verbale (ou in order to) : I came to see you. She called to ask about the meeting. Et non « for see » ou « for to see »."),
    "ing_subject": L(
        "When an action is the subject of the sentence, use -ing: Learning a language takes time. Smoking is not allowed. (Not 'Learn a language takes time'.)",
        "Quand une action est le sujet de la phrase, on emploie -ing : Learning a language takes time. Smoking is not allowed. (Et non « Learn a language takes time ».)"),
    "adjective_to": L(
        "After many adjectives, use to + base verb: easy to use, hard to say, nice to meet you, ready to start. With it: It's important to check. It's difficult for me to understand.",
        "Après beaucoup d'adjectifs, on emploie to + base verbale : easy to use, hard to say, nice to meet you, ready to start. Avec it : It's important to check. It's difficult for me to understand."),
    "used_to_form": L(
        "Used to + base verb = a past habit or state that is no longer true: I used to live in Paris. Negative and question: didn't use to, did you use to? (no -d after did).",
        "Used to + base verbale = une habitude ou un état passé qui n'est plus vrai : I used to live in Paris. Négation et question : didn't use to, did you use to? (sans -d après did)."),
    "be_used_to": L(
        "Be used to + -ing = be familiar with something, it isn't strange any more: I'm used to working late. Get used to + -ing = become familiar: You'll get used to driving on the left. Don't confuse it with used to + base verb (a past habit).",
        "Be used to + -ing = avoir l'habitude, ce n'est plus étrange : I'm used to working late. Get used to + -ing = s'habituer : You'll get used to driving on the left. À ne pas confondre avec used to + base verbale (une habitude passée)."),
    "french_infinitive": L(
        "French uses the infinitive after prepositions (sans dire, avant de partir, au lieu d'attendre, merci de venir). English uses -ing: without saying, before leaving, instead of waiting, thanks for coming.",
        "Le français emploie l'infinitif après une préposition (sans dire, avant de partir, au lieu d'attendre, merci de venir). L'anglais emploie -ing : without saying, before leaving, instead of waiting, thanks for coming."),
    "french_pour": L(
        "Pour + infinitif = to + base verb, not 'for' + verb: Je suis venu pour vous voir = I came to see you. For + -ing is only used to say what something is used for: a tool for cutting.",
        "Pour + infinitif = to + base verbale, et non « for » + verbe : Je suis venu pour vous voir = I came to see you. For + -ing sert seulement à dire à quoi sert un objet : a tool for cutting."),
    "french_que": L(
        "French 'vouloir que + subjonctif' is want + object + to in English: Je veux que tu viennes = I want you to come. Il aimerait que nous signions = He'd like us to sign. Never 'want that'.",
        "« Vouloir que + subjonctif » se dit want + complément + to en anglais : Je veux que tu viennes = I want you to come. Il aimerait que nous signions = He'd like us to sign. Jamais « want that »."),
}
