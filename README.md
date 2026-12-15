# Grammar Trainer

An English grammar trainer for learners from A1 to C1. It covers 19 grammar points. Each one has explanations, practice quizzes that explain your mistakes, and flashcards you build yourself. The interface and explanations switch between English and French. The example sentences stay in English.

Open `index.html` in any browser. The page is a single self-contained file that works offline.

## Grammar points

The home screen is an orbit map. "Grammar trainer" sits in the centre, with five families around it:

| Family | Grammar points |
|---|---|
| Verbs | Tenses, Modal verbs, The passive, Gerunds and infinitives, Phrasal verbs |
| Nouns and describing | Articles and quantifiers, Pronouns and possessives, Adjectives and adverbs, Comparatives and superlatives, Prepositions of time and place |
| Building sentences | Sentence basics, Questions and question tags, Relative clauses, Linking words |
| Real and unreal | Conditionals and wishes, Unreal past and subjunctive |
| Reporting and style | Reported speech, Participle clauses and ellipsis, Inversion and emphasis |

## Android app

The `app/` folder wraps the trainer in an Android app. The app bundles `index.html`, so it works fully offline. Every push to `main` that changes `index.html` or `app/` builds the app with GitHub Actions (`.github/workflows/build.yml`). The build publishes `GrammarTrainer.apk` as the `latest` release, ready to download on a phone.

The build signs the app when the repository has these secrets: `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS` and `KEY_PASSWORD`. These are the same four that Orbit Maps uses. Without them, it publishes a test build signed with a debug key.

## Layout

- `index.html` is the built trainer, ready to publish.
- `content/` holds one JSON content bank per grammar point, along with a review page for each bank (`review-<topic>.html`). The review pages load their JSON file, so serve the folder over HTTP to open them.
- `source/` holds the Python sources of the content banks:
  - `*_common.py` is each bank's library of mistake notes.
  - `*_units.py` holds the units and questions.
  - `build_*.py` validates a bank and writes its JSON.
- `trainer/` holds the trainer source (`practice.src.html`), its build script and the bundled three.js (MIT licence), which the flashcard desk uses.

## Rebuilding

Rebuild one content bank:

```
cd source
python3 build_basics.py ../content/basics.json
```

The tenses bank is built with `build.py`.

Then rebuild the trainer:

```
python3 trainer/build_practice.py
```

This inlines every bank and three.js into `index.html`.

## Adding a grammar point

1. Write `xx_common.py`, `xx_units.py` and `build_xx.py` in `source/`.
2. Unit ids must be unique across all banks, because the deep links (`#learn-<unit>`) find the topic from the unit id.
3. In `trainer/practice.src.html`, add the topic to:
   - `KEYS`
   - the strings (`sub_`, `tenses_`, `genhint_` with a new suffix)
   - the `T()` chain
   - the mistake fallback chain
   - the home `TOPICS` and `FAM` lists
4. Add the topic to the bank list in `trainer/build_practice.py`.
