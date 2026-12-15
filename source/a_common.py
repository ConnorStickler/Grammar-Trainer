"""Mistake library for the articles and quantifiers content bank."""
from common import L

MISTAKES = {
    "wrong_determiner": L(
        "This word doesn't fit here. Ask: is the noun countable or uncountable, singular or plural? Is it general or a specific one we both know? Is the sentence positive, negative or a question?",
        "Ce mot ne convient pas ici. Demandez-vous : le nom est-il dénombrable ou indénombrable, singulier ou pluriel ? Est-il général ou précis (connu des deux interlocuteurs) ? La phrase est-elle affirmative, négative ou interrogative ?"),
    "missing_article": L(
        "A singular countable noun can't stand alone: it needs a, an, the, my, this... I bought a car (not 'I bought car'). She's a lawyer.",
        "Un nom dénombrable singulier ne s'emploie jamais seul : il lui faut a, an, the, my, this... I bought a car (et non « I bought car »). She's a lawyer."),
    "a_an_sound": L(
        "Choose a or an by the first SOUND, not the first letter: an hour, an MBA, an email, but a university, a European country, a one-way ticket.",
        "On choisit a ou an selon le premier SON, pas la première lettre : an hour, an MBA, an email, mais a university, a European country, a one-way ticket."),
    "job_article": L(
        "In English, a job or role needs a/an: She's an engineer. I'm a teacher. (French says 'Elle est ingénieure' with no article.)",
        "En anglais, un métier ou une fonction prend a/an : She's an engineer. I'm a teacher. (Le français dit « Elle est ingénieure », sans article.)"),
    "a_with_uncountable": L(
        "Don't use a/an with uncountable nouns (advice, information, news, furniture, equipment, work, luggage, research, feedback): some advice, a piece of advice.",
        "Pas de a/an devant un nom indénombrable (advice, information, news, furniture, equipment, work, luggage, research, feedback) : some advice, a piece of advice."),
    "the_general": L(
        "For things in general, English uses no article with plurals and uncountable nouns: Dogs are loyal. I love music. Life is short. (French uses le/la/les here: J'aime la musique.)",
        "Pour parler de façon générale, l'anglais n'emploie pas d'article avec un pluriel ou un indénombrable : Dogs are loyal. I love music. Life is short. (Le français met le/la/les : J'aime la musique.)"),
    "the_specific": L(
        "Use the when the listener knows which one: it's been mentioned, it's unique, or it's made specific (the report I sent you, the sun, the manager of this shop).",
        "On emploie the quand l'interlocuteur sait de quoi il s'agit : déjà mentionné, unique, ou précisé (the report I sent you, the sun, the manager of this shop)."),
    "first_mention": L(
        "First mention: a/an. Second mention: the. I saw a flat yesterday. The flat had a balcony.",
        "Première mention : a/an. Deuxième mention : the. I saw a flat yesterday. The flat had a balcony."),
    "the_places": L(
        "No article with most countries, cities, streets, lakes and single mountains (France, Paris, Oxford Street, Lake Geneva, Mont Blanc), but the with plural or 'union' names, seas, rivers, oceans and mountain ranges (the USA, the UK, the Netherlands, the Seine, the Alps).",
        "Pas d'article avec la plupart des pays, villes, rues, lacs et sommets isolés (France, Paris, Oxford Street, Lake Geneva, Mont Blanc), mais the avec les noms pluriels ou d'« union », les mers, fleuves, océans et chaînes de montagnes (the USA, the UK, the Netherlands, the Seine, the Alps)."),
    "the_institutions": L(
        "No article when we go somewhere for its main purpose: go to school, be in hospital, go to bed, go to work, be at home, go to church, be in prison. Use the for the building itself: I went to the school to see the head.",
        "Pas d'article quand on va quelque part pour sa fonction principale : go to school, be in hospital, go to bed, go to work, be at home, go to church, be in prison. On met the pour parler du bâtiment : I went to the school to see the head."),
    "the_fixed": L(
        "Fixed expressions with no article: by car / by train, at night, at work, on foot, have breakfast / lunch / dinner, next week, last year, in March, on Monday.",
        "Expressions figées sans article : by car / by train, at night, at work, on foot, have breakfast / lunch / dinner, next week, last year, in March, on Monday."),
    "uncountable_plural": L(
        "Uncountable nouns have no plural and take a singular verb: The information is useful (not 'informations are'). The news is good. Your advice was helpful.",
        "Les indénombrables n'ont pas de pluriel et s'accordent au singulier : The information is useful (et non « informations are »). The news is good. Your advice was helpful."),
    "some_any": L(
        "Some in positive sentences, any in negatives and most questions: I've got some time. I haven't got any time. Have you got any questions? Use some in offers and requests: Would you like some coffee? Could I have some water?",
        "Some dans les phrases affirmatives, any dans les négatives et la plupart des questions : I've got some time. I haven't got any time. Have you got any questions? On met some dans les offres et demandes : Would you like some coffee? Could I have some water?"),
    "much_many": L(
        "Many with plural countable nouns (many people, many emails), much with uncountable nouns (much time, much money). In positive sentences, a lot of / lots of is more natural for both.",
        "Many avec les dénombrables pluriels (many people, many emails), much avec les indénombrables (much time, much money). Dans les phrases affirmatives, a lot of / lots of est plus naturel pour les deux."),
    "lot_of_form": L(
        "Say a lot of + noun (a lot of work) or lots of + noun. Not 'a lot work' or 'a lots of'. At the end of a sentence, just a lot: I travel a lot.",
        "On dit a lot of + nom (a lot of work) ou lots of + nom. Et non « a lot work » ou « a lots of ». En fin de phrase, simplement a lot : I travel a lot."),
    "few_little": L(
        "Few / a few with plural countable nouns (a few days), little / a little with uncountable nouns (a little time). With 'a', the meaning is positive (some, enough); without 'a', it's negative (not enough): I have a few friends here (good) / I have few friends here (sad).",
        "Few / a few avec les dénombrables pluriels (a few days), little / a little avec les indénombrables (a little time). Avec « a », le sens est positif (quelques-uns, assez) ; sans « a », il est négatif (pas assez) : I have a few friends here (positif) / I have few friends here (triste)."),
    "less_fewer": L(
        "Fewer with countable nouns (fewer people, fewer mistakes), less with uncountable nouns (less time, less money). In informal speech 'less people' is common, but in careful English use fewer.",
        "Fewer avec les dénombrables (fewer people, fewer mistakes), less avec les indénombrables (less time, less money). À l'oral, « less people » est fréquent, mais en anglais soigné on emploie fewer."),
    "most_of": L(
        "For things in general, use most + noun without the or of: Most people agree (not 'the most people' or 'most of people'). Use most of + the/my/these... for a specific group: most of the staff.",
        "Pour parler en général, on dit most + nom sans the ni of : Most people agree (et non « the most people » ou « most of people »). On emploie most of + the/my/these... pour un groupe précis : most of the staff."),
    "no_none": L(
        "No + noun (No students came), none of + the/my... + noun (None of the students came), or none alone (None came). Don't add another negative: There's no time / There isn't any time (not 'There isn't no time').",
        "No + nom (No students came), none of + the/my... + nom (None of the students came), ou none seul (None came). N'ajoutez pas une deuxième négation : There's no time / There isn't any time (et non « There isn't no time »)."),
    "each_every_all": L(
        "Every and each + singular noun and singular verb (Every employee has a badge). All + plural noun (All employees have a badge). Each for individuals in a small group, every for 'all of them, without exception'.",
        "Every et each + nom singulier et verbe au singulier (Every employee has a badge). All + nom pluriel (All employees have a badge). Each insiste sur chaque individu d'un petit groupe, every sur « tous sans exception »."),
    "french_du_de_la": L(
        "French du / de la / des often becomes some (or nothing) in English, never 'of the': Je voudrais du café = I'd like some coffee. Il y a des problèmes = There are some problems / There are problems.",
        "Du / de la / des se traduit souvent par some (ou rien), jamais par « of the » : Je voudrais du café = I'd like some coffee. Il y a des problèmes = There are some problems / There are problems."),
    "french_uncountable": L(
        "Some nouns are countable in French but uncountable in English: un conseil = a piece of advice / some advice, des informations = information, des meubles = furniture, des bagages = luggage, des nouvelles = news, des recherches = research.",
        "Certains noms dénombrables en français sont indénombrables en anglais : un conseil = a piece of advice / some advice, des informations = information, des meubles = furniture, des bagages = luggage, des nouvelles = news, des recherches = research."),
}
