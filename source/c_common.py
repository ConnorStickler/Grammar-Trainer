"""Mistake library for the conditionals content bank."""
from common import L

MISTAKES = {
    "wrong_conditional": L(
        "This form doesn't fit the meaning here. Ask: is it always true (zero), a real future possibility (first), imaginary or unlikely now (second), or about a past that didn't happen (third)?",
        "Cette forme ne correspond pas au sens ici. Demandez-vous : est-ce toujours vrai (zéro), une possibilité réelle dans le futur (premier), imaginaire ou peu probable (deuxième), ou un passé qui ne s'est pas produit (troisième) ?"),
    "will_in_if_clause": L(
        "Don't use will in the if-clause, even about the future: If it rains tomorrow, we'll stay in (not 'If it will rain'). The same rule applies after when, unless, as soon as, provided and in case.",
        "On n'emploie pas will dans la proposition en if, même pour le futur : If it rains tomorrow, we'll stay in (et non « If it will rain »). La même règle s'applique après when, unless, as soon as, provided et in case."),
    "missing_will_result": L(
        "In the first conditional, the result is in the future: will (or can, may, might, should, an imperative) + base verb. If you finish early, you'll have time for lunch.",
        "Dans le premier conditionnel, la conséquence est au futur : will (ou can, may, might, should, un impératif) + base verbale. If you finish early, you'll have time for lunch."),
    "zero_will": L(
        "For things that are always true (facts, rules, habits), use the present in both parts: If you press this button, the machine stops. If I drink coffee late, I don't sleep.",
        "Pour ce qui est toujours vrai (faits, règles, habitudes), on emploie le présent dans les deux parties : If you press this button, the machine stops. If I drink coffee late, I don't sleep."),
    "if_vs_when": L(
        "Use when for something you're sure will happen, and if for something that may or may not happen: When I get home, I'll call you (I will get home). If I get the job, I'll call you (maybe).",
        "On utilise when pour ce qui va forcément arriver, et if pour ce qui arrivera peut-être : When I get home, I'll call you (je vais rentrer). If I get the job, I'll call you (peut-être)."),
    "would_in_if_clause": L(
        "Don't put would in the if-clause. Second conditional: If I had more time (not 'If I would have more time'). Third conditional: If I had known (not 'If I would have known'). French has the same rule: si j'avais, jamais « si j'aurais ».",
        "On ne met pas would dans la proposition en if. Deuxième conditionnel : If I had more time (et non « If I would have more time »). Troisième : If I had known (et non « If I would have known »). Le français suit la même règle : si j'avais, jamais « si j'aurais »."),
    "second_form": L(
        "Second conditional: if + past simple, would + base verb. The past here doesn't mean past time, it means 'imaginary': If I lived in London, I would cycle to work.",
        "Deuxième conditionnel : if + prétérit, would + base verbale. Le prétérit n'indique pas ici le passé mais l'imaginaire : If I lived in London, I would cycle to work."),
    "were_after_if": L(
        "After if in the second conditional, were is used for all persons in careful English, and always in 'If I were you': If I were you, I'd accept. (If I was is common in speech, but not in this fixed phrase or in formal writing.)",
        "Après if dans le deuxième conditionnel, on emploie were à toutes les personnes en anglais soigné, et toujours dans « If I were you » : If I were you, I'd accept. (If I was est courant à l'oral, mais pas dans cette expression figée ni à l'écrit soutenu.)"),
    "first_vs_second": L(
        "Choose by how likely it is. Real, possible future: first conditional (If we win the contract, we'll hire two people). Unlikely or imaginary: second (If we won the lottery, we'd stop working).",
        "Choisissez selon la probabilité. Futur réel et possible : premier conditionnel (If we win the contract, we'll hire two people). Peu probable ou imaginaire : deuxième (If we won the lottery, we'd stop working)."),
    "third_form": L(
        "Third conditional: if + had + past participle, would have + past participle. If I had left earlier, I would have caught the train.",
        "Troisième conditionnel : if + had + participe passé, would have + participe passé. If I had left earlier, I would have caught the train."),
    "third_participle": L(
        "Use the past participle (3rd column) after had and after would have: had known, would have gone, had taken (not 'had knew', 'would have went').",
        "On utilise le participe passé (3e colonne) après had et après would have : had known, would have gone, had taken (et non « had knew », « would have went »)."),
    "third_missing_have": L(
        "For a result in the past, would needs have + past participle: I would have called you (not 'I would call you' or 'I would called you').",
        "Pour une conséquence dans le passé, would doit être suivi de have + participe passé : I would have called you (et non « I would call you » ou « I would called you »)."),
    "past_for_third": L(
        "When you imagine a different past, the if-clause needs the past perfect (had + past participle), not the past simple: If I had seen the email, I would have replied.",
        "Quand on imagine un passé différent, la proposition en if demande le past perfect (had + participe passé), et non le prétérit : If I had seen the email, I would have replied."),
    "mixed_time": L(
        "Mixed conditional: match each half to its own time. Past condition → present result: If I had studied medicine, I would be a doctor now. Present situation → past result: If I spoke Japanese, I would have understood the presentation.",
        "Conditionnel mixte : chaque partie suit son propre temps. Condition passée → conséquence présente : If I had studied medicine, I would be a doctor now. Situation présente → conséquence passée : If I spoke Japanese, I would have understood the presentation."),
    "unless_double_negative": L(
        "Unless already means 'if not', so don't add another negative: Unless you hurry, you'll miss the bus (= If you don't hurry). Not 'Unless you don't hurry'.",
        "Unless signifie déjà « si... ne... pas » : n'ajoutez pas de deuxième négation. Unless you hurry, you'll miss the bus (= If you don't hurry). Et non « Unless you don't hurry »."),
    "in_case_vs_if": L(
        "In case means 'as a precaution, because it might happen': Take an umbrella in case it rains (take it now, whatever happens). If means the action depends on the condition: Take a taxi if it rains (only if it rains).",
        "In case signifie « par précaution, au cas où » : Take an umbrella in case it rains (prenez-le maintenant, quoi qu'il arrive). If signifie que l'action dépend de la condition : Take a taxi if it rains (seulement s'il pleut)."),
    "provided_meaning": L(
        "Provided (that), providing, as long as and on condition that mean 'only if': You can work from home as long as you're available on Teams. They are followed by a present tense for the future.",
        "Provided (that), providing, as long as et on condition that signifient « seulement si » : You can work from home as long as you're available on Teams. Ils sont suivis d'un présent pour parler du futur."),
    "wish_present": L(
        "To wish a present situation were different, use wish / if only + past simple (were for be): I wish I had more time. I wish I were taller. Not 'I wish I have'.",
        "Pour souhaiter qu'une situation présente soit différente, on emploie wish / if only + prétérit (were pour be) : I wish I had more time. I wish I were taller. Et non « I wish I have »."),
    "wish_past": L(
        "To regret the past, use wish / if only + past perfect (had + past participle): I wish I had studied harder. I wish I hadn't said that.",
        "Pour regretter le passé, on emploie wish / if only + past perfect (had + participe passé) : I wish I had studied harder. I wish I hadn't said that."),
    "wish_would": L(
        "Wish + would is for other people's annoying habits or things you want to change but can't control: I wish you would stop interrupting. Don't use it about yourself ('I wish I would') or for states ('I wish I would have a car' → I wish I had a car).",
        "Wish + would sert à exprimer l'agacement face aux habitudes des autres ou à ce qu'on ne contrôle pas : I wish you would stop interrupting. On ne l'emploie ni pour soi-même (« I wish I would ») ni pour un état (« I wish I would have a car » → I wish I had a car)."),
    "si_transfer": L(
        "The French pattern is the same: si + présent → futur (first), si + imparfait → conditionnel (second), si + plus-que-parfait → conditionnel passé (third). Imparfait = past simple, plus-que-parfait = past perfect, conditionnel = would.",
        "Le schéma est le même qu'en français : si + présent → futur (premier), si + imparfait → conditionnel (deuxième), si + plus-que-parfait → conditionnel passé (troisième). Imparfait = prétérit, plus-que-parfait = past perfect, conditionnel = would."),
    "regretter_transfer": L(
        "French 'regretter' or 'j'aimerais que' becomes wish: Je regrette de ne pas être venu = I wish I had come. J'aimerais avoir plus de temps = I wish I had more time. Note the tense goes one step back into the past.",
        "« Regretter » ou « j'aimerais que » se traduit par wish : Je regrette de ne pas être venu = I wish I had come. J'aimerais avoir plus de temps = I wish I had more time. Le temps recule d'un cran vers le passé."),
}
