# Android Interview MCQ

A quiz site with **1,301 multiple-choice questions** for Android interview prep, covering Kotlin, Coroutines, Flow, Android fundamentals, Views & RecyclerView, Jetpack, Jetpack Compose, performance & runtime internals, libraries (OkHttp, Retrofit, Dagger/Hilt, RxJava, Glide), architecture & design patterns, system design, testing & tooling, Java core, and code-output scenarios.

Topics follow [amitshekhariitbhu/android-interview-questions](https://github.com/amitshekhariitbhu/android-interview-questions). The questions and explanations were written for this project; they are not copied from the linked articles.

## Features
- **Practice mode**: instant feedback with an explanation after each answer
- **Timed exam**: 45 s per question, results and per-topic scores at the end
- **My mistakes** and **Starred** review modes
- Search across the whole bank
- Options shuffled every time; keyboard shortcuts (1–4 to answer, Enter for next)
- Progress stored in the browser (localStorage)

## Run locally
The page loads `questions.json` with `fetch`, so serve the folder over HTTP:

```sh
python3 -m http.server 8000
# open http://localhost:8000
```

## Data format
- `data/<topic>.json`: source files, one per topic. Each question is `[question, correctAnswer, wrong1, wrong2, wrong3, explanation]`. The correct answer is always stored first; the site shuffles options at runtime.
- `questions.json`: all topics combined, one question per line as `[topicId, question, correct, wrong1, wrong2, wrong3, explanation]`.

Questions support Markdown-style inline code (`` `code` ``) and fenced code blocks.

## Contributing
Found a wrong answer or want to add questions? Edit the topic file under `data/`, regenerate `questions.json`, and open a PR.
