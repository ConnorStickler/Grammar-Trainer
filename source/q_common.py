"""Mistake library for the questions and question tags content bank."""
from common import L

MISTAKES = {
    "wrong_question": L(
        "Check the question pattern: (question word) + auxiliary + subject + base verb. Ask yourself: is the question word the subject? Is it a direct or an indirect question? Is it a tag?",
        "Vérifiez la structure : (mot interrogatif) + auxiliaire + sujet + base verbale. Demandez-vous : le mot interrogatif est-il sujet ? La question est-elle directe ou indirecte ? Est-ce un tag ?"),
    "missing_aux": L(
        "Ordinary verbs need do, does or did to make a question: Does she work in Lyon? Where do you live? (not 'She works in Lyon?', 'Where you live?').",
        "Les verbes ordinaires ont besoin de do, does ou did pour former une question : Does she work in Lyon? Where do you live? (et non « She works in Lyon? », « Where you live? »)."),
    "word_order_q": L(
        "In a question, the auxiliary comes before the subject: Why didn't you call? Have you finished? Who were you talking to? (not 'Why you didn't call?').",
        "Dans une question, l'auxiliaire se place avant le sujet : Why didn't you call? Have you finished? Who were you talking to? (et non « Why you didn't call? »)."),
    "aux_agreement": L(
        "Match the auxiliary to the subject and the time: does with he / she / it, do with I / you / we / they, did for the past; was with I / he / she / it, were with you / we / they.",
        "Accordez l'auxiliaire avec le sujet et le temps : does avec he / she / it, do avec I / you / we / they, did pour le passé ; was avec I / he / she / it, were avec you / we / they."),
    "base_after_aux": L(
        "After do, does or did, the main verb is in the base form: Did you go? Does she work? (not 'Did you went?', 'Does she works?'). After have, use the past participle: Have you finished?",
        "Après do, does ou did, le verbe principal est à la base verbale : Did you go? Does she work? (et non « Did you went? », « Does she works? »). Après have, on emploie le participe passé : Have you finished?"),
    "aux_no_do": L(
        "Be, perfect have and modals (can, will, should...) make questions on their own, without do: Are you ready? Has he left? Can you help? (not 'Do you are...', 'Do you can...').",
        "Be, have (au present perfect) et les modaux (can, will, should...) forment seuls leurs questions, sans do : Are you ready? Has he left? Can you help? (et non « Do you are... », « Do you can... »)."),
    "how_phrases": L(
        "How long = duration (depuis combien de temps, combien de temps). How often = frequency. How much + uncountable, how many + plural. Not 'since how long' or 'how many time'.",
        "How long = la durée (depuis combien de temps, combien de temps). How often = la fréquence. How much + indénombrable, how many + pluriel. Pas de « since how long » ni de « how many time »."),
    "preposition_end_q": L(
        "In everyday questions, the preposition goes at the end: Who did you send it to? What are you looking for? In formal English it can go first, but then use whom: To whom did you send it? Never 'to who'.",
        "Dans les questions courantes, la préposition va à la fin : Who did you send it to? What are you looking for? En anglais soutenu, elle peut venir en tête, mais avec whom : To whom did you send it? Jamais « to who »."),
    "subject_question_do": L(
        "When who, what or which is the subject (it did the action), don't use do / does / did: Who called you? What happened? Which team won? (not 'Who did call', 'What did happen').",
        "Quand who, what ou which est sujet (il fait l'action), on n'emploie pas do / does / did : Who called you? What happened? Which team won? (et non « Who did call », « What did happen »)."),
    "object_question": L(
        "When who or what is the object (someone else did the action to it), use auxiliary + subject + verb: Who did you see? What did she say? Check the meaning: Who called Anna? (Anna received the call) is not Who did Anna call? (Anna made the call).",
        "Quand who ou what est complément (quelqu'un d'autre fait l'action), on emploie auxiliaire + sujet + verbe : Who did you see? What did she say? Attention au sens : Who called Anna? (Anna a reçu l'appel) n'est pas Who did Anna call? (Anna a appelé)."),
    "negative_q_form": L(
        "Negative questions use the short form before the subject (Don't you...? Haven't you...? Isn't it...?) or the full form after it (Do you not...?). Not 'Do not you...?'.",
        "Les questions négatives emploient la forme contractée devant le sujet (Don't you...? Haven't you...? Isn't it...?) ou la forme pleine après le sujet (Do you not...?). Pas de « Do not you...? »."),
    "negative_q_use": L(
        "A negative question shows surprise (Haven't you finished yet?) or expects yes (Isn't it lovely? = I think it is). Answer about the facts: yes = it is true, no = it isn't. Didn't you get my email? No, I didn't. English has no word for si: Yes, I do!",
        "Une question négative exprime la surprise (Haven't you finished yet?) ou attend un oui (Isn't it lovely? = je trouve que oui). On répond selon les faits : yes = c'est vrai, no = ce n'est pas vrai. Didn't you get my email? No, I didn't. L'anglais n'a pas de « si » : Yes, I do!"),
    "indirect_order": L(
        "After Can you tell me, Do you know, I wonder, I'd like to know..., use statement order (subject + verb): Can you tell me where the station is? (not 'where is the station').",
        "Après Can you tell me, Do you know, I wonder, I'd like to know..., on emploie l'ordre de l'affirmation (sujet + verbe) : Can you tell me where the station is? (et non « where is the station »)."),
    "indirect_do": L(
        "Indirect questions have no do / does / did: the verb goes back to its normal form. What time does it open? → Do you know what time it opens? How much does it cost? → Could you tell me how much it costs?",
        "Les questions indirectes n'ont pas de do / does / did : le verbe reprend sa forme normale. What time does it open? → Do you know what time it opens? How much does it cost? → Could you tell me how much it costs?"),
    "if_whether": L(
        "A yes / no question becomes if or whether in an indirect question: Is she coming? → I wonder if / whether she's coming. Use whether with or, or in formal English.",
        "Une question fermée devient if ou whether dans une question indirecte : Is she coming? → I wonder if / whether she's coming. On préfère whether avec or, ou dans un style soutenu."),
    "tag_form": L(
        "A question tag repeats the auxiliary with the opposite form and a subject pronoun: positive sentence → negative tag (You're French, aren't you?), negative sentence → positive tag (They didn't come, did they?).",
        "Un tag reprend l'auxiliaire à la forme inverse avec un pronom sujet : phrase affirmative → tag négatif (You're French, aren't you?), phrase négative → tag affirmatif (They didn't come, did they?)."),
    "tag_aux": L(
        "Use the auxiliary of the sentence: be → be, have (perfect) → have, can → can. With no auxiliary, use do / does / did: She works here, doesn't she? You've met Paul, haven't you?",
        "On reprend l'auxiliaire de la phrase : be → be, have (present perfect) → have, can → can. S'il n'y en a pas, on emploie do / does / did : She works here, doesn't she? You've met Paul, haven't you?"),
    "tag_special": L(
        "Special tags: I am → aren't I? Let's → shall we? Imperatives → will you? / won't you? Nobody, somebody, everybody → they. Nothing, something → it. There is → isn't there? Words like never, nobody make the sentence negative, so the tag is positive.",
        "Tags particuliers : I am → aren't I? Let's → shall we? Impératif → will you? / won't you? Nobody, somebody, everybody → they. Nothing, something → it. There is → isn't there? Never, nobody rendent la phrase négative : le tag est donc affirmatif."),
    "so_neither": L(
        "To say 'me too', use so + auxiliary + subject: I love jazz. So do I. After a negative, use neither / nor + positive auxiliary + subject: I can't swim. Neither can I. Use the same auxiliary as the first sentence.",
        "Pour dire « moi aussi », on emploie so + auxiliaire + sujet : I love jazz. So do I. Après une phrase négative, neither / nor + auxiliaire affirmatif + sujet : I can't swim. Neither can I (moi non plus). On reprend l'auxiliaire de la première phrase."),
    "reply_question": L(
        "To show interest or surprise, reply with a short question using the same auxiliary and a pronoun: I'm getting married! Are you? She's left. Has she? (= she has left).",
        "Pour montrer de l'intérêt ou de la surprise, on répond par une courte question avec le même auxiliaire et un pronom : I'm getting married! Are you? She's left. Has she? (= she has left)."),
    "french_questions": L(
        "English has no word for est-ce que and no n'est-ce pas. Est-ce que tu viens ? = Are you coming? N'est-ce pas ? = a tag (isn't it?, don't you?...). In speech, intonation questions (You're ready?) exist, but the standard form puts the auxiliary first.",
        "L'anglais n'a pas d'équivalent à « est-ce que » ni à « n'est-ce pas ». Est-ce que tu viens ? = Are you coming? N'est-ce pas ? = un tag (isn't it?, don't you?...). À l'oral, les questions par intonation (You're ready?) existent, mais la forme standard place l'auxiliaire en tête."),
}
