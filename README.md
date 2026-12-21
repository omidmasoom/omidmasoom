# AI Engineer Academy

Native iOS training app that takes a learner from zero to hero as an AI engineer. Every lesson has teaching content and a quiz. Passing at 70% unlocks the next lesson.

## What you get

- 8 modules, 24 lessons, 120 quiz questions
- Path from foundations through ML, deep learning, transformers, LLMs, RAG, agents, evaluation, safety, and production
- Progress, streaks, bookmarks, missed-question review, and search
- On-device progress storage

## Open and run

1. Install [XcodeGen](https://github.com/yonaskolb/XcodeGen) if you need to regenerate the project: `brew install xcodegen`
2. From this folder: `xcodegen generate`
3. Open `AIEngineerAcademy.xcodeproj` in Xcode
4. Choose an iPhone simulator and run

Or build from the command line:

```bash
xcodebuild -scheme AIEngineerAcademy -destination 'platform=iOS Simulator,name=iPhone 17' -quiet
```

## Curriculum map

| Level | Module |
| --- | --- |
| Zero | Foundations of AI Engineering |
| Apprentice | Python, Data, and Math |
| Builder | Classical Machine Learning |
| Builder | Deep Learning |
| Practitioner | NLP and Transformers |
| Practitioner | Large Language Models |
| Specialist | Agents, Evaluation, and Safety |
| Hero | Production and Hero Skills |
