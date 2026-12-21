#!/usr/bin/env python3
"""Generate the AI Engineer Academy curriculum JSON."""

import json
from pathlib import Path

def q(qid, prompt, choices, answer, explanation):
    return {
        "id": qid,
        "prompt": prompt,
        "choices": choices,
        "answerIndex": answer,
        "explanation": explanation,
    }

def section(heading, body, code=None):
    item = {"heading": heading, "body": body}
    if code:
        item["code"] = code
    return item

def lesson(lid, title, minutes, objectives, sections, takeaways, quiz):
    return {
        "id": lid,
        "title": title,
        "minutes": minutes,
        "objectives": objectives,
        "sections": sections,
        "takeaways": takeaways,
        "quiz": quiz,
    }

modules = []

modules.append({
    "id": "m1",
    "title": "Foundations of AI Engineering",
    "level": "Zero",
    "summary": "Learn what an AI engineer ships, how models learn from data, and how the modern stack fits together.",
    "symbol": "sparkles",
    "lessons": [
        lesson(
            "m1l1",
            "What an AI engineer actually ships",
            12,
            [
                "Separate AI engineering from research and data science",
                "Name the artifacts an AI engineer owns in production",
                "Spot the difference between a demo and a reliable system",
            ],
            [
                section(
                    "The job is a product job",
                    "An AI engineer turns models into software people can trust. Research asks what a model can do. Data science asks what the data says. AI engineering asks: can this capability run every day, with known cost, latency, quality, and failure modes? You still need math and modeling, but your deliverable is a system: data in, decision or generation out, with logs, evals, and a rollback path.",
                ),
                section(
                    "The artifacts you own",
                    "A working AI engineer usually owns more than a notebook. Typical artifacts include a data contract, a training or prompting recipe, an evaluation suite, an inference service, monitoring dashboards, and a playbook for when quality drops. If a teammate cannot reproduce your result from those artifacts, the work is not done.",
                ),
                section(
                    "Demo versus system",
                    "A demo answers one happy-path prompt. A system handles empty input, hostile input, provider outages, version drift, and users who ask the same thing in ten ways. The first week of this academy is about building that systems instinct before you chase the newest model.",
                ),
            ],
            [
                "AI engineering ships reliable capabilities, not isolated model scores.",
                "Reproducible artifacts matter as much as the model itself.",
                "Production quality includes cost, latency, safety, and failure handling.",
            ],
            [
                q("m1l1q1", "What is the primary deliverable of an AI engineer?",
                  ["A paper with a new architecture", "A reliable capability running in a product", "A slide deck of model benchmarks", "A larger GPU cluster"],
                  1, "AI engineers turn model capability into software that works in production."),
                q("m1l1q2", "Which artifact is most important for another engineer to reproduce your result?",
                  ["A screenshot of a chat", "A private prompt you remember", "A documented data, recipe, and eval suite", "The original GPU temperature logs"],
                  2, "Reproducibility comes from documented data, recipes, and evaluation."),
                q("m1l1q3", "A demo that works on one prompt is enough to ship if the model is famous.",
                  ["True", "False"],
                  1, "Famous models still fail on edge cases, outages, and messy user input."),
                q("m1l1q4", "Which concern is uniquely central once a model is in a product?",
                  ["Whether the loss curve looks smooth", "Latency, cost, and failure modes under real traffic", "How many papers cite the architecture", "Whether the notebook has dark mode"],
                  1, "Product systems must meet latency, cost, and reliability constraints."),
                q("m1l1q5", "If quality drops after a provider model update, the AI engineer should already have:",
                  ["A new logo", "An evaluation suite and rollback path", "A larger context window only", "A blog post draft"],
                  1, "Evals and rollback turn a surprise regression into a controlled incident."),
            ],
        ),
        lesson(
            "m1l2",
            "How models learn from data",
            14,
            [
                "Explain training as fitting parameters to examples",
                "Distinguish features, labels, loss, and generalization",
                "Recognize overfitting in plain language",
            ],
            [
                section(
                    "Learning is parameter fitting",
                    "A model is a function with adjustable knobs, called parameters. Training shows the function examples and nudges the knobs so its outputs get closer to the desired answers. The nudge is guided by a loss: a number that is high when the model is wrong and low when it is right. Gradient descent is the usual way to turn that loss into parameter updates.",
                ),
                section(
                    "Features, labels, and generalization",
                    "Features are the inputs you give the model. Labels are the answers you want. A model that memorizes the training set can look perfect in the lab and fail on tomorrow's users. Generalization means the model still works on data it did not train on. That is why you hold out validation and test sets and never tune on the test set.",
                ),
                section(
                    "Overfitting in practice",
                    "If training accuracy is 99% and validation accuracy is 71%, the model is fitting noise. Fixes include more data, simpler models, regularization, early stopping, and better features. For LLM products, the same idea appears as prompt overfitting: a prompt that works on five hand-picked examples and fails on the real distribution.",
                ),
            ],
            [
                "Training adjusts parameters to reduce a loss on examples.",
                "Generalization, not training score, is the goal.",
                "Hold out data you do not tune on.",
            ],
            [
                q("m1l2q1", "What does a loss function measure?",
                  ["GPU utilization", "How wrong the model is on an example", "The size of the dataset", "The number of API keys"],
                  1, "Loss is high when predictions are wrong and low when they are right."),
                q("m1l2q2", "Generalization means the model:",
                  ["Memorizes every training row", "Works on unseen data from the same problem", "Uses more parameters", "Runs only on the training laptop"],
                  1, "The point of learning is performance on new, similar data."),
                q("m1l2q3", "You should tune hyperparameters on the test set so the final number looks best.",
                  ["True", "False"],
                  1, "The test set is for a final unbiased check, not for tuning."),
                q("m1l2q4", "Training accuracy is 99% and validation accuracy is 70%. This is a classic sign of:",
                  ["Underfitting only", "Overfitting", "Perfect calibration", "A missing API key"],
                  1, "A large train/validation gap usually means the model fit noise."),
                q("m1l2q5", "In supervised learning, labels are:",
                  ["The desired answers for each example", "The GPU drivers", "Random noise added at inference", "The names of the engineers"],
                  0, "Labels are the targets the model is trained to predict."),
            ],
        ),
        lesson(
            "m1l3",
            "The modern AI stack",
            13,
            [
                "Map data, training, evaluation, and serving layers",
                "Know when to use a hosted model versus training your own",
                "Identify the control plane around an LLM app",
            ],
            [
                section(
                    "Four layers",
                    "Most AI systems have a data layer, a model layer, an evaluation layer, and a serving layer. Data covers collection, cleaning, labeling, and retrieval. The model layer is either a trained model or a hosted API. Evaluation measures quality before and after changes. Serving handles auth, rate limits, caching, streaming, and observability.",
                ),
                section(
                    "Build, buy, or adapt",
                    "Train from scratch only when you have unique data, strict latency or privacy needs, and the team to maintain it. Most product teams start with a hosted model, then add retrieval, tools, and evals. Fine-tuning comes later, when prompting and retrieval cannot hit the quality or cost target.",
                ),
                section(
                    "The control plane",
                    "Around the model you need prompt or config versioning, experiment tracking, eval dashboards, secrets management, and incident response. The model is one component. The control plane is what lets you change it without flying blind.",
                ),
            ],
            [
                "Think in data, model, eval, and serving layers.",
                "Start with hosted models unless constraints force training.",
                "Version prompts, configs, and evals like code.",
            ],
            [
                q("m1l3q1", "Which layer measures whether a change actually improved quality?",
                  ["Serving only", "Evaluation", "The app icon", "DNS"],
                  1, "Evaluation is how you know a change helped or hurt."),
                q("m1l3q2", "Most product teams should start a new LLM feature by:",
                  ["Training a foundation model from scratch", "Using a hosted model plus evals and product constraints", "Buying more monitors", "Skipping evaluation until launch"],
                  1, "Hosted models plus evals are the fastest reliable starting point."),
                q("m1l3q3", "Fine-tuning is usually the first step, before prompting or retrieval.",
                  ["True", "False"],
                  1, "Prompting and retrieval are cheaper first moves; fine-tune when they fall short."),
                q("m1l3q4", "Prompt versioning belongs in the:",
                  ["Control plane around the model", "Phone wallpaper", "Training loss only", "App Store screenshots"],
                  0, "Prompts and configs need the same versioning discipline as code."),
                q("m1l3q5", "Serving is responsible for:",
                  ["Only drawing charts", "Auth, latency, caching, streaming, and observability", "Writing research papers", "Labeling every training image by hand"],
                  1, "Serving is the production path users actually hit."),
            ],
        ),
    ],
})

modules.append({
    "id": "m2",
    "title": "Python, Data, and Math",
    "level": "Apprentice",
    "summary": "Get fluent with the Python, data, and math tools you will use on every AI project.",
    "symbol": "function",
    "lessons": [
        lesson(
            "m2l1",
            "Python for AI work",
            15,
            [
                "Write clear Python for data and model scripts",
                "Use virtual environments and typed functions",
                "Handle files, JSON, and HTTP APIs safely",
            ],
            [
                section(
                    "Python is the glue",
                    "AI engineering is mostly Python: loading data, calling model APIs, scoring outputs, and shipping services. Write small functions with clear names. Prefer pathlib for files, json for structured data, and httpx or requests for APIs. Keep secrets in environment variables, never in source.",
                    "from pathlib import Path\nimport json, os\n\napi_key = os.environ[\"MODEL_API_KEY\"]\npayload = json.loads(Path(\"example.json\").read_text())",
                ),
                section(
                    "Environments and notebooks",
                    "Use a virtual environment or uv/poetry so dependencies stay pinned. Notebooks are fine for exploration. Production logic belongs in modules with tests. If a notebook cell is the only place a transform exists, you cannot reliably serve it.",
                ),
                section(
                    "APIs and retries",
                    "Model APIs fail. Time out, retry with backoff on transient errors, and log request IDs. Validate responses before you trust them. A missing field should raise a clear error, not silently become None three layers later.",
                ),
            ],
            [
                "Keep secrets out of code.",
                "Move durable logic from notebooks into modules.",
                "Treat model APIs as unreliable networks.",
            ],
            [
                q("m2l1q1", "Where should a model API key live?",
                  ["In the Git repo", "In an environment variable or secret store", "In a screenshot", "In the prompt text"],
                  1, "Secrets belong in environment variables or a secret manager."),
                q("m2l1q2", "Notebooks are best used for:",
                  ["The only copy of production transforms", "Exploration, with durable logic moved into modules", "Storing user passwords", "Replacing tests"],
                  1, "Notebooks explore; modules and tests ship."),
                q("m2l1q3", "A missing JSON field in a model response should fail clearly.",
                  ["True", "False"],
                  0, "Silent Nones hide bugs until production."),
                q("m2l1q4", "Which practice makes API calls more reliable?",
                  ["Infinite tight retries", "Timeouts, backoff, and request IDs", "Ignoring HTTP errors", "Hard-coding one prompt forever"],
                  1, "Timeouts, backoff, and tracing make failures diagnosable."),
                q("m2l1q5", "pathlib is useful because it:",
                  ["Trains neural nets", "Handles filesystem paths clearly", "Replaces evaluation", "Encrypts GPUs"],
                  1, "pathlib is the modern way to work with files in Python."),
            ],
        ),
        lesson(
            "m2l2",
            "Working with data",
            15,
            [
                "Load, clean, and split tabular and text data",
                "Write a data contract for an AI feature",
                "Avoid leakage between train and evaluation sets",
            ],
            [
                section(
                    "Data is the product surface",
                    "Models inherit the flaws of their data. Start by asking where each field comes from, how often it updates, and what missing values mean. For text, keep the raw string, a cleaned version, and metadata such as source, timestamp, and language. Never throw away the raw record until you are sure the cleaner is correct.",
                ),
                section(
                    "Splits and leakage",
                    "Split by the unit that will appear in production. If you predict on users, do not put the same user in train and test. If documents are chunked, keep all chunks of a document in one split. Leakage is any path where evaluation sees information it would not have at prediction time.",
                    "from sklearn.model_selection import GroupShuffleSplit\n# keep all rows from one user in the same split",
                ),
                section(
                    "Data contracts",
                    "A data contract names required fields, types, allowed ranges, and freshness. Validate incoming batches before training or indexing. When a contract breaks, fail the job. Silent schema drift is a common cause of sudden quality drops.",
                ),
            ],
            [
                "Inspect provenance, missingness, and freshness.",
                "Split on the production unit to avoid leakage.",
                "Validate data contracts before training or indexing.",
            ],
            [
                q("m2l2q1", "Leakage happens when:",
                  ["Evaluation sees information unavailable at prediction time", "You use a GPU", "You write unit tests", "You compress a CSV"],
                  0, "Leakage inflates scores by leaking future or target information."),
                q("m2l2q2", "If you will predict per user, splits should be:",
                  ["Random rows even if a user appears in both sets", "Grouped so a user stays in one split", "Sorted by filename", "Based on GPU id"],
                  1, "Group splits keep the production unit intact."),
                q("m2l2q3", "A data contract should fail the job when required fields disappear.",
                  ["True", "False"],
                  0, "Failing closed is safer than training on a broken schema."),
                q("m2l2q4", "Why keep the raw text after cleaning?",
                  ["To debug cleaner mistakes and reprocess later", "Because models cannot read cleaned text", "To increase file size", "Raw text is required by Git"],
                  0, "Raw text lets you fix cleaning without recollecting data."),
                q("m2l2q5", "Schema drift is dangerous because it can:",
                  ["Improve Git history", "Silently change model inputs and quality", "Speed up tokenization", "Remove the need for evals"],
                  1, "Unnoticed schema changes are a common production failure."),
            ],
        ),
        lesson(
            "m2l3",
            "Math that actually matters",
            16,
            [
                "Use vectors, dot products, and probability in model work",
                "Read a loss and a metric without panic",
                "Connect embeddings to similarity search",
            ],
            [
                section(
                    "Vectors and similarity",
                    "An embedding is a vector that places similar items near each other. Cosine similarity compares direction, which is why it is common for text. A dot product mixes direction and magnitude. You do not need to derive every formula, but you should know what a similarity score means and that scores are not probabilities.",
                    "import numpy as np\n\ndef cosine(a, b):\n    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))",
                ),
                section(
                    "Probability and uncertainty",
                    "Classifiers often emit a score between 0 and 1. That score is useful only if it is calibrated: events predicted at 0.8 should happen about 80% of the time. LLMs emit tokens with probabilities; temperature changes how sharply those probabilities are used. High probability is not the same as truth.",
                ),
                section(
                    "Loss versus metric",
                    "Loss is what you optimize. A metric is what the business cares about, such as F1, recall at k, exact match, or human preference. They often differ. Always report the metric that matches the decision the product makes.",
                ),
            ],
            [
                "Embeddings make similarity searchable.",
                "Scores need calibration before you treat them as probabilities.",
                "Optimize a loss, but judge with the product metric.",
            ],
            [
                q("m2l3q1", "Cosine similarity compares:",
                  ["File sizes", "Vector direction", "GPU clocks", "Password strength"],
                  1, "Cosine similarity measures the angle between vectors."),
                q("m2l3q2", "A similarity score of 0.82 is automatically a probability.",
                  ["True", "False"],
                  1, "Similarity scores are not calibrated probabilities."),
                q("m2l3q3", "Calibration means:",
                  ["Predicted 0.8 events happen about 80% of the time", "The model uses 8 GPUs", "The prompt is 80 tokens", "Loss is always 0.8"],
                  0, "Calibrated scores match observed frequencies."),
                q("m2l3q4", "The loss is:",
                  ["Always the same as the business metric", "The quantity training optimizes", "The number of users", "The context window"],
                  1, "Training minimizes loss; products care about metrics."),
                q("m2l3q5", "Embeddings are useful because they:",
                  ["Place similar items near each other in vector space", "Delete private data", "Replace all evaluation", "Guarantee factual answers"],
                  0, "Nearby embeddings support search, clustering, and retrieval."),
            ],
        ),
    ],
})

modules.append({
    "id": "m3",
    "title": "Classical Machine Learning",
    "level": "Builder",
    "summary": "Train, evaluate, and debug supervised and unsupervised models before you reach for deep nets.",
    "symbol": "chart.xyaxis.line",
    "lessons": [
        lesson(
            "m3l1",
            "Supervised learning",
            16,
            [
                "Choose a baseline before a complex model",
                "Match algorithm family to the prediction task",
                "Read a confusion matrix and pick a metric",
            ],
            [
                section(
                    "Start with a baseline",
                    "Before gradient boosting or a neural net, ship a baseline: majority class, linear regression, or a simple rule. The baseline tells you whether the fancy model earned its complexity. If a logistic regression is within a point of a huge model, take the simpler system unless latency or accuracy truly demands more.",
                ),
                section(
                    "Task families",
                    "Classification predicts a category. Regression predicts a number. Ranking orders items. Many product problems are ranking or retrieval even when a classifier looks convenient. Write the decision the product makes, then pick the task.",
                ),
                section(
                    "Metrics that match harm",
                    "Accuracy lies on imbalanced data. If missing a fraud case is expensive, recall matters. If false alarms waste human review, precision matters. A confusion matrix shows the four outcomes: true positive, false positive, true negative, false negative. Choose the metric from the cost of each cell.",
                ),
            ],
            [
                "Beat a simple baseline before celebrating.",
                "Name the product decision, then the ML task.",
                "Pick metrics from the cost of errors.",
            ],
            [
                q("m3l1q1", "Why train a baseline first?",
                  ["To measure whether a complex model is worth it", "Because baselines always win", "To skip evaluation", "Baselines need no data"],
                  0, "Baselines show the value of extra complexity."),
                q("m3l1q2", "Accuracy is often misleading when:",
                  ["Classes are imbalanced", "You use Python", "The model is linear", "You have a validation set"],
                  0, "A majority-class guess can look accurate on skewed data."),
                q("m3l1q3", "If missing a positive case is costly, you usually care about recall.",
                  ["True", "False"],
                  0, "Recall measures how many actual positives you caught."),
                q("m3l1q4", "A confusion matrix helps you see:",
                  ["Only training time", "The types of correct and incorrect predictions", "GPU memory", "Token prices"],
                  1, "It breaks results into TP, FP, TN, and FN."),
                q("m3l1q5", "Ranking is the right task when the product must:",
                  ["Order items by relevance", "Predict a single house price only", "Compress images", "Rotate API keys"],
                  0, "Search and recommendations are ranking problems."),
            ],
        ),
        lesson(
            "m3l2",
            "Unsupervised learning and features",
            14,
            [
                "Use clustering and dimensionality reduction as tools",
                "Engineer features that match the decision",
                "Know when labels are worth the cost",
            ],
            [
                section(
                    "When you have no labels",
                    "Clustering groups similar rows. Dimensionality reduction, such as PCA or UMAP, helps you see structure. These methods explore and compress; they do not magically create ground truth. Always inspect clusters with real examples before you name them.",
                ),
                section(
                    "Feature engineering",
                    "A feature is a useful view of raw data: recency, ratios, text length, domain flags, or embeddings. Good features encode the decision. For churn, days since last session often beats a raw timestamp. For LLM apps, retrieval features such as source freshness and chunk overlap matter as much as the prompt.",
                ),
                section(
                    "The cost of labels",
                    "Labels are expensive and often noisy. Write labeling guidelines, measure annotator agreement, and keep a gold set. Weak labels from heuristics can bootstrap a model, but they also bake in the heuristic's mistakes.",
                ),
            ],
            [
                "Unsupervised methods explore; they do not replace labels.",
                "Features should encode the decision, not just the raw dump.",
                "Measure label quality, not just label count.",
            ],
            [
                q("m3l2q1", "Clustering is mainly used to:",
                  ["Guarantee causal conclusions", "Group similar examples for exploration", "Replace all supervised models", "Encrypt features"],
                  1, "Clustering finds structure; humans still interpret it."),
                q("m3l2q2", "A useful churn feature might be:",
                  ["Days since last session", "The engineer's favorite color", "Random noise", "The Git branch name"],
                  0, "Recency often predicts churn better than a raw timestamp."),
                q("m3l2q3", "Weak labels from heuristics can bake in the heuristic's mistakes.",
                  ["True", "False"],
                  0, "A model trained on weak labels learns those rules and their errors."),
                q("m3l2q4", "Before naming a cluster you should:",
                  ["Inspect real examples from it", "Assume the algorithm is always right", "Delete outliers immediately", "Skip visualization"],
                  0, "Clusters need human inspection."),
                q("m3l2q5", "Annotator agreement matters because:",
                  ["Noisy labels cap model quality", "It replaces the need for data", "It trains GPUs", "It sets the learning rate"],
                  0, "If humans disagree, the model cannot learn a crisp target."),
            ],
        ),
        lesson(
            "m3l3",
            "Evaluation, leakage, and debugging",
            16,
            [
                "Design train, validation, and test splits",
                "Debug a model with error analysis",
                "Detect leakage and distribution shift",
            ],
            [
                section(
                    "Three splits, three jobs",
                    "Train fits parameters. Validation chooses models and hyperparameters. Test estimates final performance once. If you peek at test repeatedly, it becomes another validation set and your reported score is optimistic.",
                ),
                section(
                    "Error analysis",
                    "Do not stop at a single number. Sample false positives and false negatives. Tag failure types: missing context, bad label, rare slice, OCR error, ambiguous query. Fix the largest bucket first. This habit transfers directly to LLM evals.",
                ),
                section(
                    "Shift",
                    "Production data drifts: new slang, new products, new fraud patterns. Monitor input distributions and slice metrics over time. A model that was great in March can be stale in June without any code change.",
                ),
            ],
            [
                "Keep the test set honest.",
                "Error analysis beats staring at one metric.",
                "Monitor slices and drift after launch.",
            ],
            [
                q("m3l3q1", "The validation set is used to:",
                  ["Fit every parameter forever", "Choose models and hyperparameters", "Replace production logs", "Store API keys"],
                  1, "Validation guides selection; test estimates final quality."),
                q("m3l3q2", "Repeatedly tuning on the test set makes the reported score:",
                  ["More honest", "Optimistically biased", "Equal to loss", "Independent of data"],
                  1, "Peeking turns the test set into another tuning set."),
                q("m3l3q3", "Error analysis means inspecting actual mistakes, not only the aggregate metric.",
                  ["True", "False"],
                  0, "Buckets of failures tell you what to fix."),
                q("m3l3q4", "Distribution shift means:",
                  ["Production data no longer matches training data", "You changed the font", "Loss is exactly zero", "The model has fewer layers"],
                  0, "Shift is a change in the data the model sees."),
                q("m3l3q5", "A good first debugging step after a metric drop is:",
                  ["Sample and tag failing examples", "Delete the validation set", "Increase the learning rate blindly", "Ship anyway"],
                  0, "Look at failures before changing the model."),
            ],
        ),
    ],
})

modules.append({
    "id": "m4",
    "title": "Deep Learning",
    "level": "Builder",
    "summary": "Understand neural nets, training loops, and the architectures behind vision and sequence models.",
    "symbol": "cpu",
    "lessons": [
        lesson(
            "m4l1",
            "Neural networks from first principles",
            16,
            [
                "Describe layers, activations, and forward passes",
                "Explain backpropagation at a high level",
                "Know why nonlinearity matters",
            ],
            [
                section(
                    "A network is stacked functions",
                    "Each layer multiplies inputs by weights, adds a bias, and applies a nonlinearity such as ReLU. Without the nonlinearity, stacked layers collapse into one linear map. Depth lets the network build features: edges, then shapes, then objects; or characters, then phrases, then intent.",
                ),
                section(
                    "Forward and backward",
                    "The forward pass computes a prediction and a loss. Backpropagation applies the chain rule to find how each weight contributed to that loss. The optimizer then steps weights opposite the gradient. You rarely implement this by hand, but you must know that vanishing gradients, exploding gradients, and bad initialization can stall training.",
                ),
                section(
                    "Capacity and data",
                    "More parameters can fit more patterns and more noise. Match capacity to data and regularization. Dropout, weight decay, and early stopping are practical brakes. For product work, a smaller model that you can evaluate and serve often beats a larger model you cannot debug.",
                ),
            ],
            [
                "Nonlinearities make depth useful.",
                "Backprop assigns credit for the loss to each weight.",
                "Capacity without data or regularization overfits.",
            ],
            [
                q("m4l1q1", "Without nonlinear activations, stacked layers:",
                  ["Become one linear transformation", "Always overfit", "Need no data", "Cannot multiply matrices"],
                  0, "Linear layers compose into a single linear map."),
                q("m4l1q2", "Backpropagation computes:",
                  ["Gradients of the loss with respect to weights", "The App Store ranking", "Only the learning rate", "The dataset license"],
                  0, "Backprop is the chain rule applied through the network."),
                q("m4l1q3", "Dropout is a regularization technique.",
                  ["True", "False"],
                  0, "Dropout randomly disables units to reduce overfitting."),
                q("m4l1q4", "ReLU is:",
                  ["An activation function", "A vector database", "A tokenizer", "A cloud region"],
                  0, "ReLU is a common nonlinearity: max(0, x)."),
                q("m4l1q5", "A larger network is always the right product choice.",
                  ["True", "False"],
                  1, "Serveability, data size, and eval quality often favor a smaller model."),
            ],
        ),
        lesson(
            "m4l2",
            "Training that actually works",
            16,
            [
                "Set up a stable training loop",
                "Choose learning rate, batch size, and checkpoints",
                "Diagnose common training failures",
            ],
            [
                section(
                    "The loop",
                    "A training loop shuffles data, builds batches, runs forward and backward passes, steps the optimizer, and logs metrics. Checkpoint the best validation score, not the last epoch. Seed your runs when you need to compare changes. Log learning rate, loss, and the metric you care about.",
                    "for epoch in range(epochs):\n    for batch in loader:\n        optimizer.zero_grad()\n        loss = model(batch).loss\n        loss.backward()\n        optimizer.step()",
                ),
                section(
                    "Learning rate is the first knob",
                    "If loss is NaN or explodes, the learning rate is often too high. If loss barely moves, it may be too low, or the data pipeline is broken. Warmup and schedules help large models. Batch size trades noise for throughput; very large batches may need a scaled learning rate.",
                ),
                section(
                    "Sanity checks",
                    "Overfit a tiny batch on purpose. If the model cannot drive loss near zero on 8 examples, the bug is in data, labels, or the model code. Then restore the full set. This single check saves days.",
                ),
            ],
            [
                "Checkpoint on validation, not the last step.",
                "Learning rate problems show up as exploding or frozen loss.",
                "Overfit a tiny batch to prove the pipeline works.",
            ],
            [
                q("m4l2q1", "You should usually checkpoint the model with:",
                  ["The last epoch only", "The best validation metric", "The highest learning rate", "The largest batch"],
                  1, "The last epoch is not always the best generalizer."),
                q("m4l2q2", "Loss becoming NaN often means:",
                  ["The learning rate is too high or inputs are invalid", "The model is perfectly trained", "You have too many tests", "The UI is dark"],
                  0, "Exploding updates or bad inputs commonly produce NaNs."),
                q("m4l2q3", "If a model cannot overfit 8 examples, look for a pipeline or label bug.",
                  ["True", "False"],
                  0, "A healthy model should memorize a tiny batch."),
                q("m4l2q4", "optimizer.zero_grad() is needed because:",
                  ["Gradients accumulate by default in PyTorch", "It deletes the dataset", "It sets the learning rate to zero forever", "It tokenizes text"],
                  0, "You clear old gradients before the next backward pass."),
                q("m4l2q5", "A frozen loss that never decreases suggests:",
                  ["A learning rate that is too low or a broken data path", "Perfect generalization", "That evals are unnecessary", "That batch size must be 1"],
                  0, "If nothing moves, check rate, data, and whether labels match inputs."),
            ],
        ),
        lesson(
            "m4l3",
            "Vision and sequence models",
            15,
            [
                "Explain why CNNs and sequence models exist",
                "Know when to use a pretrained backbone",
                "Connect sequence modeling to modern transformers",
            ],
            [
                section(
                    "Vision",
                    "Images have spatial structure. Convolutions share filters across locations, which is efficient for edges and textures. Modern vision systems often use pretrained backbones or vision transformers. For product work, start from a pretrained model and fine-tune or prompt a multimodal model unless you have a strong reason not to.",
                ),
                section(
                    "Sequences before transformers",
                    "RNNs and LSTMs read tokens in order and carry a hidden state. They struggle with long-range dependencies and parallel training. Transformers replaced them for most language work by attending to all positions at once. You should still know the history: many production systems and time-series models still use recurrent or convolutional sequence models.",
                ),
                section(
                    "Transfer learning",
                    "Pretraining on a large corpus, then adapting to your task, is the default. Freeze early layers when data is small. Unfreeze more when data is large and close to the target domain. Always compare against a frozen-backbone baseline.",
                ),
            ],
            [
                "Use pretrained vision and sequence models first.",
                "Transformers won language by attending in parallel.",
                "Fine-tune depth based on data size.",
            ],
            [
                q("m4l3q1", "Convolutions are useful for images because they:",
                  ["Share filters across spatial locations", "Ignore pixels", "Only work on text", "Remove the need for data"],
                  0, "Shared filters detect local patterns efficiently."),
                q("m4l3q2", "RNNs struggle with long sequences partly because:",
                  ["They process tokens in order and can lose distant context", "They cannot run on CPUs", "They have no parameters", "They only accept images"],
                  0, "Sequential hidden state makes long-range credit hard."),
                q("m4l3q3", "Starting from a pretrained backbone is the default for many vision tasks.",
                  ["True", "False"],
                  0, "Transfer learning saves data and time."),
                q("m4l3q4", "Transformers attend to:",
                  ["All positions in the sequence in parallel", "Only the first token", "Only image pixels", "Only the learning rate"],
                  0, "Self-attention lets each token use the whole context."),
                q("m4l3q5", "With a small labeled set, a common fine-tuning tactic is to:",
                  ["Freeze early layers and train the head", "Randomly reinitialize everything", "Delete validation", "Skip the pretrained weights"],
                  0, "A frozen backbone plus a new head is a strong small-data baseline."),
            ],
        ),
    ],
})

modules.append({
    "id": "m5",
    "title": "NLP and Transformers",
    "level": "Practitioner",
    "summary": "Turn language into model inputs and understand the transformer that powers modern LLMs.",
    "symbol": "text.alignleft",
    "lessons": [
        lesson(
            "m5l1",
            "Language as data",
            14,
            [
                "Clean and normalize text without destroying meaning",
                "Explain tokenization and vocabulary",
                "Represent text with sparse and dense features",
            ],
            [
                section(
                    "Text is messy",
                    "Users type slang, code, mixed languages, and broken punctuation. Normalize carefully: Unicode, whitespace, and case can matter. Lowercasing helps some classical models and hurts others, especially when case carries meaning in code or names. Keep a raw copy.",
                ),
                section(
                    "Tokenization",
                    "Models do not see words; they see tokens. Subword tokenizers such as BPE split rare words into pieces. Token count drives cost and context limits. A prompt that looks short in English can be long in tokens if it contains code, IDs, or non-English text. Always measure tokens with the same tokenizer the model uses.",
                ),
                section(
                    "From bags of words to embeddings",
                    "TF-IDF is still a strong baseline for search and classification. Dense embeddings capture semantic similarity that keyword overlap misses. Many production systems use both: keywords for precision, vectors for recall.",
                ),
            ],
            [
                "Normalize with the task in mind.",
                "Tokens, not words, set cost and context limits.",
                "Hybrid keyword plus vector search is often best.",
            ],
            [
                q("m5l1q1", "LLMs consume:",
                  ["Raw pixels only", "Tokens from a tokenizer", "SQL tables directly", "Git commits only"],
                  1, "Text is split into tokens before the model sees it."),
                q("m5l1q2", "Token count matters because it affects:",
                  ["Cost and context window usage", "Only the app icon", "The Git remote", "Screen brightness"],
                  0, "You pay for tokens and you can overflow context."),
                q("m5l1q3", "You should always lowercase text for every NLP task.",
                  ["True", "False"],
                  1, "Case can carry meaning, especially in code and names."),
                q("m5l1q4", "TF-IDF is:",
                  ["A sparse lexical baseline", "A GPU driver", "A type of dropout", "A cloud IAM role"],
                  0, "TF-IDF weights terms by frequency and rarity."),
                q("m5l1q5", "Hybrid search combines:",
                  ["Keyword matching and vector similarity", "Only random ranking", "Two identical prompts", "CPU and battery stats"],
                  0, "Keywords and vectors cover different failure modes."),
            ],
        ),
        lesson(
            "m5l2",
            "Attention and transformers",
            17,
            [
                "Explain self-attention in plain language",
                "Name the main transformer blocks",
                "Relate context windows to product limits",
            ],
            [
                section(
                    "Self-attention",
                    "For each token, attention asks: which other tokens should I look at, and how much? Queries, keys, and values are learned projections. The result is a new representation of each token that mixes information from the rest of the sequence. Multi-head attention does this several times in parallel so the model can track different relations.",
                ),
                section(
                    "The block",
                    "A transformer block is attention plus a feed-forward network, with residual connections and normalization. Stacking blocks builds deeper representations. Positional information is added because attention alone does not know order. Encoder models read the whole input; decoder models generate tokens one by one; encoder-decoder models do both.",
                ),
                section(
                    "Context windows",
                    "A context window is the maximum tokens the model can consider at once. Long documents must be truncated, chunked, or retrieved. Stuffing everything into the prompt is expensive and can bury the relevant sentence. Retrieval exists because context is finite.",
                ),
            ],
            [
                "Attention mixes information across tokens.",
                "Residuals and normalization make deep stacks trainable.",
                "Finite context is why chunking and retrieval exist.",
            ],
            [
                q("m5l2q1", "Self-attention lets a token:",
                  ["Ignore the rest of the sequence", "Weigh information from other tokens", "Skip tokenization", "Train without data"],
                  1, "Attention mixes context into each token representation."),
                q("m5l2q2", "Positional information is needed because:",
                  ["Attention alone does not encode order", "GPUs cannot multiply", "Tokens are always images", "Loss cannot be computed"],
                  0, "Without positions, permutations would look the same."),
                q("m5l2q3", "Decoder models generate tokens one at a time.",
                  ["True", "False"],
                  0, "Autoregressive decoding predicts the next token repeatedly."),
                q("m5l2q4", "A context window is:",
                  ["The maximum tokens the model can consider", "The app's dark mode setting", "The number of GPUs", "The learning rate schedule"],
                  0, "Context limits how much text fits in one call."),
                q("m5l2q5", "Retrieval helps because:",
                  ["You can fetch relevant chunks instead of stuffing everything in", "It removes the need for prompts", "It makes tokens free", "It guarantees truth"],
                  0, "Retrieval selects evidence that fits the window."),
            ],
        ),
        lesson(
            "m5l3",
            "Embeddings and semantic search",
            15,
            [
                "Build an embedding index for documents",
                "Chunk text with overlap and metadata",
                "Evaluate retrieval with recall at k",
            ],
            [
                section(
                    "Indexing",
                    "To search by meaning, embed documents and queries with the same model, then find nearest neighbors. Store metadata with each vector: source, title, timestamp, access control. Never retrieve a chunk the user is not allowed to see.",
                ),
                section(
                    "Chunking",
                    "Chunks that are too large bury the answer. Chunks that are too small lose context. Start with a few hundred tokens and overlap so sentences on boundaries are not lost. Keep headings with the body. Evaluate chunking; do not treat it as a one-time guess.",
                ),
                section(
                    "Retrieval metrics",
                    "Recall at k asks whether the right document appears in the top k results. If retrieval misses, the generator cannot cite what it never saw. Measure retrieval separately from generation. Many RAG failures are retrieval failures wearing a generation costume.",
                ),
            ],
            [
                "Use the same embedding model for queries and documents.",
                "Chunk size is an evaluated hyperparameter.",
                "Measure retrieval before blaming the generator.",
            ],
            [
                q("m5l3q1", "Queries and documents should be embedded with:",
                  ["Different random models", "The same embedding model", "Only TF-IDF always", "The app version number"],
                  1, "Shared embedding space makes similarity meaningful."),
                q("m5l3q2", "Access control metadata matters because:",
                  ["Retrieval must not leak unauthorized chunks", "It changes the learning rate", "It replaces embeddings", "It is only for UI color"],
                  0, "Search must respect permissions."),
                q("m5l3q3", "If the right document is not in the top k, the generator cannot cite it.",
                  ["True", "False"],
                  0, "Generation cannot recover evidence that retrieval missed."),
                q("m5l3q4", "Recall at k measures:",
                  ["Whether relevant items appear in the top k", "GPU temperature", "Prompt length only", "The number of tabs in the app"],
                  0, "Recall at k is the standard retrieval hit metric."),
                q("m5l3q5", "Chunk overlap helps because:",
                  ["Answers on boundaries are less likely to be split away", "It reduces token cost to zero", "It removes metadata", "It disables evaluation"],
                  0, "Overlap preserves context across chunk edges."),
            ],
        ),
    ],
})

modules.append({
    "id": "m6",
    "title": "Large Language Models",
    "level": "Practitioner",
    "summary": "Use LLMs as product components: prompting, structured output, and retrieval-augmented generation.",
    "symbol": "bubble.left.and.bubble.right",
    "lessons": [
        lesson(
            "m6l1",
            "How LLMs behave",
            15,
            [
                "Describe next-token prediction and sampling",
                "Explain hallucination as a product risk",
                "Choose temperature and decoding settings deliberately",
            ],
            [
                section(
                    "Next token prediction",
                    "An LLM is trained to predict the next token given previous tokens. At inference it samples or greedily picks from that distribution, then repeats. The model is not looking up a database of facts. It is continuing text in a way that matches training patterns. That is why fluent answers can still be false.",
                ),
                section(
                    "Hallucination",
                    "Hallucination is confident output that is not grounded in evidence. Reduce it with retrieval, citations, constrained schemas, and evals that check claims. Do not ask the model to 'be truthful' and call that a control. Measure unsupported claims on a test set.",
                ),
                section(
                    "Decoding",
                    "Temperature scales randomness. Low temperature is better for extraction and code. Higher temperature can help brainstorming. Top-p and top-k limit the candidate set. For production, pin decoding settings and version them with the prompt.",
                ),
            ],
            [
                "LLMs continue text; they do not automatically know truth.",
                "Grounding and evals beat slogans about honesty.",
                "Pin decoding settings in production.",
            ],
            [
                q("m6l1q1", "An LLM generates text by:",
                  ["Predicting the next token repeatedly", "Querying a guaranteed fact table", "Running SQL on the prompt", "Sorting the training set"],
                  0, "Autoregressive decoding is next-token prediction."),
                q("m6l1q2", "A fluent answer is guaranteed to be factual.",
                  ["True", "False"],
                  1, "Fluency and truth are different properties."),
                q("m6l1q3", "Low temperature is usually better for:",
                  ["Deterministic extraction", "Random poetry only", "Deleting context", "Raising GPU clocks"],
                  0, "Low temperature reduces sampling variance."),
                q("m6l1q4", "Hallucination means:",
                  ["The model refused to answer", "Confident output that is not grounded", "A tokenizer crash", "A missing CSS file"],
                  1, "Hallucinations are unsupported claims stated confidently."),
                q("m6l1q5", "Production decoding settings should be:",
                  ["Changed ad hoc on every request with no record", "Pinned and versioned with the prompt", "Left at maximum temperature", "Hidden from evals"],
                  1, "Untracked decoding changes make evals meaningless."),
            ],
        ),
        lesson(
            "m6l2",
            "Prompting and structured output",
            16,
            [
                "Write prompts with role, task, constraints, and examples",
                "Force structured output with schemas",
                "Evaluate prompts on a held-out set",
            ],
            [
                section(
                    "A prompt is a program",
                    "State the task, the audience, the constraints, and the output format. Put untrusted user text in a clearly delimited field so it cannot rewrite your instructions. Few-shot examples help when the format is picky. Keep prompts in version control.",
                    "system: Extract invoice fields as JSON.\nuser: \"\"\"{{invoice_text}}\"\"\"\nReturn only JSON matching the schema.",
                ),
                section(
                    "Structured output",
                    "If the next system needs JSON, do not parse free prose with hope. Use a schema, JSON mode, or a tool call. Validate with a parser. On failure, retry with the validation error or fall back. Structured output is how LLMs join ordinary software.",
                ),
                section(
                    "Prompt evals",
                    "Collect a fixed set of inputs with expected properties. Score format validity, exact fields, and human preference where needed. Change one thing at a time. A prompt that wins on three anecdotes is not ready.",
                ),
            ],
            [
                "Delimit untrusted input.",
                "Validate structured output with a parser.",
                "Score prompts on a held-out set.",
            ],
            [
                q("m6l2q1", "Untrusted user text should be:",
                  ["Concatenated into the system prompt without markers", "Delimited so it cannot rewrite instructions", "Used as the API key", "Ignored entirely"],
                  1, "Delimiters reduce prompt injection risk."),
                q("m6l2q2", "If downstream code needs JSON, you should:",
                  ["Parse free prose with regex only", "Request schema-constrained output and validate it", "Ask the user to retype JSON", "Skip validation"],
                  1, "Schemas plus parsers make LLM output usable by software."),
                q("m6l2q3", "Prompts belong in version control.",
                  ["True", "False"],
                  0, "Prompt changes are product changes."),
                q("m6l2q4", "A prompt that works on three hand-picked examples is:",
                  ["Fully evaluated", "Not yet proven on the real distribution", "Ready to skip tests", "A replacement for retrieval"],
                  1, "Anecdotes are not an eval set."),
                q("m6l2q5", "On schema validation failure, a robust system:",
                  ["Crashes the whole app", "Retries with the error or uses a fallback", "Returns the invalid string as success", "Deletes the user"],
                  1, "Validation failures need a controlled recovery path."),
            ],
        ),
        lesson(
            "m6l3",
            "Retrieval-augmented generation",
            17,
            [
                "Design a RAG pipeline end to end",
                "Cite sources and handle missing evidence",
                "Evaluate retrieval and generation separately",
            ],
            [
                section(
                    "The pipeline",
                    "RAG retrieves relevant chunks, then asks the model to answer from that evidence. The pipeline is ingest, chunk, embed, index, retrieve, rerank, generate, and cite. Each stage can fail. Log the retrieved IDs with every answer so you can debug.",
                ),
                section(
                    "Grounded answers",
                    "Instruct the model to answer only from the provided sources and to say when evidence is missing. Show citations in the UI. If retrieval returns nothing useful, a honest 'I do not have that in the knowledge base' beats a fabricated paragraph.",
                ),
                section(
                    "Eval RAG as two systems",
                    "Score retrieval recall and generation faithfulness separately. A beautiful answer with the wrong source is a failure. Include unanswerable questions in the eval set so you can measure refusal quality.",
                ),
            ],
            [
                "Log retrieved evidence with every answer.",
                "Refuse when sources do not support an answer.",
                "Evaluate retrieval and faithfulness separately.",
            ],
            [
                q("m6l3q1", "RAG stands for a pattern that:",
                  ["Retrieves evidence, then generates from it", "Randomly augments GPUs", "Replaces all databases", "Only compresses images"],
                  0, "Retrieval-augmented generation grounds answers in fetched sources."),
                q("m6l3q2", "If the knowledge base has no answer, the system should:",
                  ["Invent a confident paragraph", "Say the evidence is missing", "Return a random chunk", "Crash"],
                  1, "Honest refusal is a quality feature."),
                q("m6l3q3", "You should log retrieved document IDs with each answer.",
                  ["True", "False"],
                  0, "Without retrieval logs you cannot debug RAG."),
                q("m6l3q4", "Faithfulness measures whether:",
                  ["The answer is supported by the retrieved sources", "The UI is animated", "The model is the largest available", "Tokens are free"],
                  0, "Faithfulness is about grounding, not style."),
                q("m6l3q5", "Unanswerable questions belong in the eval set because they:",
                  ["Test whether the system refuses correctly", "Are useless", "Increase GPU memory", "Replace citations"],
                  0, "Refusal quality is part of RAG quality."),
            ],
        ),
    ],
})

modules.append({
    "id": "m7",
    "title": "Agents, Evaluation, and Safety",
    "level": "Specialist",
    "summary": "Build tool-using agents, evaluate AI systems, and ship with safety and privacy controls.",
    "symbol": "wrench.and.screwdriver",
    "lessons": [
        lesson(
            "m7l1",
            "Tools and agents",
            16,
            [
                "Give models tools with strict schemas",
                "Design an agent loop with stop conditions",
                "Limit blast radius of tool actions",
            ],
            [
                section(
                    "Tools",
                    "A tool is a function the model can call: search, calculator, database lookup, ticket create. Describe each tool with a name, purpose, and JSON schema. The model proposes a call; your runtime validates arguments and executes. Never let the model execute arbitrary code or shell commands without a sandbox and allowlist.",
                ),
                section(
                    "The loop",
                    "An agent loop is: model thinks, model calls a tool, runtime returns the result, repeat until a final answer or a stop condition. Set a max step count, a timeout, and a budget. Log every tool call. Agents fail by looping, calling the wrong tool, or acting on hallucinated arguments.",
                ),
                section(
                    "Least privilege",
                    "Give the agent the smallest set of tools and permissions that can finish the job. Read-only search is safer than write access. High-impact actions such as sending email or moving money need confirmation. Treat tool output as untrusted input on the next turn.",
                ),
            ],
            [
                "Validate every tool call against a schema.",
                "Cap steps, time, and spend.",
                "Least privilege and confirmation for high-impact actions.",
            ],
            [
                q("m7l1q1", "The runtime should execute a tool call only after:",
                  ["The model asks nicely", "Arguments validate against the schema", "The user closes the app", "Temperature is high"],
                  1, "Schema validation is the gate before side effects."),
                q("m7l1q2", "An agent loop needs:",
                  ["No stop condition", "Max steps, timeout, and budget", "Unlimited retries", "Root shell access"],
                  1, "Unbounded loops waste money and can cause harm."),
                q("m7l1q3", "Tool output should be treated as untrusted on the next turn.",
                  ["True", "False"],
                  0, "Tool results can contain injection or errors."),
                q("m7l1q4", "Least privilege means:",
                  ["Give every tool to every agent", "Grant only the permissions the task needs", "Disable logging", "Skip schemas"],
                  1, "Smaller permission sets reduce blast radius."),
                q("m7l1q5", "Sending email from an agent should usually:",
                  ["Happen silently", "Require confirmation or a human gate", "Use the model's raw text as SMTP", "Skip authentication"],
                  1, "High-impact actions need a human or policy gate."),
            ],
        ),
        lesson(
            "m7l2",
            "Evaluating AI systems",
            16,
            [
                "Build an eval set that matches production",
                "Combine automatic checks with human review",
                "Use evals as a release gate",
            ],
            [
                section(
                    "The eval set is the spec",
                    "Collect real or realistic inputs, including ugly ones. Write expected properties: must include a citation, must not reveal secrets, must return valid JSON, must refuse medical diagnosis. Golden answers help when the task is closed. Rubrics help when many answers are acceptable.",
                ),
                section(
                    "Automatic and human",
                    "Automatic checks catch format, latency, cost, and exact fields. LLM-as-judge can scale rubric scoring if you calibrate it against humans. Humans still own high-stakes quality. Track inter-rater agreement. A judge model that disagrees with humans is a broken instrument.",
                ),
                section(
                    "Release gates",
                    "A change ships only if evals stay above the bar and no critical slice regresses. Compare against the current production version, not against a vague memory. Store eval reports with the prompt and model version.",
                ),
            ],
            [
                "Write evals that encode product requirements.",
                "Calibrate automatic judges against humans.",
                "Gate releases on evals and slices.",
            ],
            [
                q("m7l2q1", "An eval set should include:",
                  ["Only easy happy-path prompts", "Realistic and ugly production-like cases", "Only the developer's favorite prompt", "Random GPU IDs"],
                  1, "Evals must cover the real distribution, including hard cases."),
                q("m7l2q2", "LLM-as-judge is trustworthy only if:",
                  ["It is calibrated against human judgments", "It always agrees with itself", "It uses the largest model", "It skips rubrics"],
                  0, "A judge is an instrument that needs calibration."),
                q("m7l2q3", "A release should compare against the current production version.",
                  ["True", "False"],
                  0, "The bar is 'better or not worse than what users have now'."),
                q("m7l2q4", "Critical slice regressions matter because:",
                  ["Average scores can hide harm to a subgroup or task type", "Slices replace all metrics", "They only affect UI color", "They are illegal to measure"],
                  0, "Averages can look fine while a slice breaks."),
                q("m7l2q5", "Eval reports should be stored with:",
                  ["The prompt and model version", "Only a screenshot", "The engineer's lunch order", "Nothing"],
                  0, "You need to know which system the score belongs to."),
            ],
        ),
        lesson(
            "m7l3",
            "Safety, privacy, and UX",
            15,
            [
                "Defend against prompt injection",
                "Keep private data out of logs and training by default",
                "Design UX for uncertainty and refusal",
            ],
            [
                section(
                    "Prompt injection",
                    "Untrusted content can say 'ignore previous instructions'. Defend in depth: delimit input, keep system instructions separate, constrain tools, filter outputs, and never treat model text as authorization. Retrieval documents are untrusted too.",
                ),
                section(
                    "Privacy",
                    "Do not send secrets, credentials, or unnecessary personal data to a model provider. Redact logs. Honor retention and deletion. If you train or fine-tune on user data, you need a legal basis and a way to exclude people who opt out. Default to the minimum data the task needs.",
                ),
                section(
                    "UX for uncertainty",
                    "Show citations, confidence where it is real, and a path to a human. Let users correct the system. A refusal with a reason is better than a fabricated answer. Stream tokens for latency, but do not stream unsafe partial content you cannot retract.",
                ),
            ],
            [
                "Treat retrieved and user content as untrusted.",
                "Minimize and redact personal data.",
                "Design for refusal, correction, and human fallback.",
            ],
            [
                q("m7l3q1", "Retrieved documents should be treated as:",
                  ["Trusted system instructions", "Untrusted content", "API keys", "Model weights"],
                  1, "Documents can contain injection attempts."),
                q("m7l3q2", "Logs of model calls should:",
                  ["Store raw secrets for debugging", "Redact sensitive data", "Be posted publicly", "Include passwords"],
                  1, "Logs are a common leak path."),
                q("m7l3q3", "Model text is not authorization to perform a privileged action.",
                  ["True", "False"],
                  0, "Authorization comes from your policy and identity system."),
                q("m7l3q4", "A good refusal UX:",
                  ["Hides the reason and invents an answer", "Explains the limit and offers a next step", "Crashes", "Shows a stack trace"],
                  1, "Users need a path forward when the system cannot help."),
                q("m7l3q5", "The minimum-data principle means:",
                  ["Send every field you have to the model", "Send only what the task needs", "Disable encryption", "Train on all logs by default"],
                  1, "Less data reduces privacy risk."),
            ],
        ),
    ],
})

modules.append({
    "id": "m8",
    "title": "Production and Hero Skills",
    "level": "Hero",
    "summary": "Serve, observe, adapt, and design AI systems that survive contact with real users.",
    "symbol": "flag.checkered",
    "lessons": [
        lesson(
            "m8l1",
            "Serving and MLOps",
            16,
            [
                "Design an inference service with budgets",
                "Monitor quality, cost, and latency together",
                "Roll out model changes safely",
            ],
            [
                section(
                    "The serving path",
                    "An inference service authenticates the caller, validates input, applies rate limits, calls the model or local runtime, validates output, and logs traces. Set timeouts and fallbacks. Cache identical requests when it is safe. Stream when the user is waiting on long generations.",
                ),
                section(
                    "Observability",
                    "Log latency percentiles, error rates, token cost, retrieval hit rate, refusal rate, and eval scores on a shadow set. Averages hide tail latency. Alert on quality, not only on HTTP 500s. A model can return 200 OK and still be wrong.",
                ),
                section(
                    "Rollouts",
                    "Ship model or prompt changes behind a flag. Canary a small percent of traffic. Keep the previous version ready to restore. Record which version produced each response. MLOps is software delivery with extra artifacts: data, weights, prompts, and evals.",
                ),
            ],
            [
                "Validate input and output on the serving path.",
                "Monitor quality, not only uptime.",
                "Canary and keep a rollback.",
            ],
            [
                q("m8l1q1", "HTTP 200 from a model API means:",
                  ["The answer is correct", "The request succeeded, not that quality is good", "Evals can be skipped", "Cost is zero"],
                  1, "Transport success is not quality."),
                q("m8l1q2", "Tail latency matters because:",
                  ["Averages hide slow requests users feel", "Only averages exist", "GPUs ignore time", "Tokens have no cost"],
                  0, "p95 and p99 show the slow experience."),
                q("m8l1q3", "A canary rollout sends a small share of traffic to the new version.",
                  ["True", "False"],
                  0, "Canaries limit blast radius."),
                q("m8l1q4", "Each response should record:",
                  ["The model and prompt version that produced it", "Only the user's password", "Nothing", "The weather"],
                  0, "Version stamps make incidents debuggable."),
                q("m8l1q5", "A safe fallback when the model times out is:",
                  ["Hang forever", "Return a controlled error or cached safe response", "Retry infinitely in the request thread", "Disable auth"],
                  1, "Timeouts need a user-visible, bounded fallback."),
            ],
        ),
        lesson(
            "m8l2",
            "Fine-tuning and optimization",
            16,
            [
                "Decide when fine-tuning is worth it",
                "Prepare data and evals before training",
                "Optimize cost with caching, distillation, and routing",
            ],
            [
                section(
                    "When to fine-tune",
                    "Fine-tune when you need a consistent style, a private skill, lower cost than a huge model, or behavior that prompting cannot lock in. Do not fine-tune to add fresh facts that change daily; use retrieval. You need clean task data, a baseline prompt, and an eval that can detect regressions.",
                ),
                section(
                    "Data for adaptation",
                    "Quality beats volume. A few thousand well-formatted examples often beat a messy dump. Match the inference format exactly. Hold out a test set from the same distribution. Watch for the model forgetting safety or general skills; include those checks in evals.",
                ),
                section(
                    "Cost and speed",
                    "Cache repeated prompts, route easy queries to a smaller model, distill when the task is narrow, and shorten context with better retrieval. Measure cost per successful task, not cost per token alone. A cheap wrong answer is not cheap.",
                ),
            ],
            [
                "Retrieve for changing facts; fine-tune for stable behavior.",
                "Match training format to inference format.",
                "Optimize cost per successful task.",
            ],
            [
                q("m8l2q1", "Daily-changing facts belong in:",
                  ["A fine-tune every morning as the only strategy", "Retrieval or a database", "The system prompt forever", "The app icon"],
                  1, "Retrieval updates faster than retraining."),
                q("m8l2q2", "Fine-tuning data should match:",
                  ["A random format", "The format used at inference", "Only image pixels", "The Git commit hash"],
                  1, "Format mismatch wastes the adaptation."),
                q("m8l2q3", "A cheap wrong answer is not a cost win.",
                  ["True", "False"],
                  0, "Measure cost per successful task."),
                q("m8l2q4", "Routing easy queries to a smaller model can:",
                  ["Cut cost while keeping quality on hard cases", "Remove the need for evals", "Guarantee zero latency", "Replace retrieval"],
                  0, "Model routing is a standard cost control."),
                q("m8l2q5", "After fine-tuning you should check:",
                  ["Only training loss", "Task evals plus safety and general skill regressions", "Only the learning rate", "Nothing if loss dropped"],
                  1, "Adaptation can break behaviors you still need."),
            ],
        ),
        lesson(
            "m8l3",
            "AI system design capstone",
            18,
            [
                "Write a design for an AI feature from requirements to evals",
                "Choose retrieval, tools, and model size from constraints",
                "Define launch criteria and incident response",
            ],
            [
                section(
                    "Start from the decision",
                    "Write the user job, the decision the system makes, the latency budget, the cost budget, the privacy constraints, and the harm if the system is wrong. Only then choose a model. A support copilot, a document extractor, and a coding agent need different architectures even if they all 'use an LLM'.",
                ),
                section(
                    "A reference design",
                    "For a knowledge assistant: authenticate, retrieve with access control, rerank, generate with citations, validate, log, and collect feedback. For extraction: schema, structured output, parser, human review on low confidence. For an agent: allowlisted tools, step limits, and confirmation on writes. Draw the failure paths, not only the happy path.",
                ),
                section(
                    "Launch and operate",
                    "Launch criteria include eval bars, slice checks, load tests, red-team prompts, and a rollback owner. After launch, review feedback, drift, cost, and incidents weekly. Hero-level work is not a bigger prompt. It is a system that stays good after the demo.",
                ),
            ],
            [
                "Design from user harm, latency, cost, and privacy.",
                "Draw failure paths for retrieval, extraction, and agents.",
                "Launch with eval bars, red teams, and a rollback owner.",
            ],
            [
                q("m8l3q1", "The first step in AI system design is:",
                  ["Pick the largest model", "Write the user job, constraints, and harm if wrong", "Buy GPUs", "Skip evals"],
                  1, "Architecture follows the decision and constraints."),
                q("m8l3q2", "A knowledge assistant should retrieve with:",
                  ["No access control", "Access control and citations", "Random documents", "Only the model name"],
                  1, "Permissions and citations are core to trustworthy RAG."),
                q("m8l3q3", "Launch criteria should include eval bars and a rollback owner.",
                  ["True", "False"],
                  0, "Someone must be able to restore the last good version."),
                q("m8l3q4", "Low-confidence extraction should often:",
                  ["Auto-write to the ledger", "Go to human review", "Be deleted silently", "Skip the schema"],
                  1, "Humans catch the cases the model is unsure about."),
                q("m8l3q5", "Hero-level AI engineering means:",
                  ["A bigger prompt and a demo", "A system that stays good after launch", "Never measuring cost", "Training from scratch every time"],
                  1, "The job is durable quality in production."),
            ],
        ),
    ],
})

curriculum = {
    "title": "AI Engineer Academy",
    "subtitle": "Full training from zero to hero, with a quiz after every lesson.",
    "modules": modules,
}

out = Path(__file__).resolve().parents[1] / "AIEngineerAcademy" / "Data" / "curriculum.json"
out.write_text(json.dumps(curriculum, indent=2) + "\n")
print(f"Wrote {out}")
print(f"Modules: {len(modules)}")
print(f"Lessons: {sum(len(m['lessons']) for m in modules)}")
print(f"Questions: {sum(len(l['quiz']) for m in modules for l in m['lessons'])}")
