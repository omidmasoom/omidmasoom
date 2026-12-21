import SwiftUI

struct QuizView: View {
    let lesson: Lesson
    let curriculum: Curriculum
    @Environment(ProgressStore.self) private var store
    @Environment(\.dismiss) private var dismiss

    @State private var index = 0
    @State private var selected: Int?
    @State private var revealed = false
    @State private var correctCount = 0
    @State private var missedIDs: [String] = []
    @State private var finished = false

    private var question: QuizQuestion { lesson.quiz[index] }

    var body: some View {
        Group {
            if lesson.quiz.isEmpty {
                ContentUnavailableView("No quiz", systemImage: "questionmark.circle", description: Text("This lesson has no questions yet."))
            } else if finished {
                QuizResultView(
                    lesson: lesson,
                    curriculum: curriculum,
                    score: QuizScoring.score(correct: correctCount, total: lesson.quiz.count),
                    correctCount: correctCount,
                    total: lesson.quiz.count,
                    missedIDs: missedIDs,
                    onRetake: reset
                )
            } else {
                quizBody
            }
        }
        .background(Theme.canvas.ignoresSafeArea())
        .navigationTitle("Quiz")
        .navigationBarTitleDisplayMode(.inline)
        .toolbar(.hidden, for: .tabBar)
        .toolbarBackground(.visible, for: .navigationBar)
    }

    private var quizBody: some View {
        VStack(alignment: .leading, spacing: 18) {
            ProgressView(value: Double(index + (revealed ? 1 : 0)), total: Double(lesson.quiz.count))
                .tint(Theme.cyan)
            Text("Question \(index + 1) of \(lesson.quiz.count)")
                .font(.caption.weight(.semibold))
                .foregroundStyle(.secondary)
            Text(question.prompt)
                .font(.title3.bold())

            ForEach(Array(question.choices.enumerated()), id: \.offset) { choiceIndex, choice in
                Button {
                    guard !revealed else { return }
                    selected = choiceIndex
                } label: {
                    HStack {
                        Text(choice)
                            .multilineTextAlignment(.leading)
                            .foregroundStyle(.primary)
                        Spacer()
                        if revealed {
                            if choiceIndex == question.answerIndex {
                                Image(systemName: "checkmark.circle.fill").foregroundStyle(Theme.mint)
                            } else if choiceIndex == selected {
                                Image(systemName: "xmark.circle.fill").foregroundStyle(Theme.coral)
                            }
                        } else if selected == choiceIndex {
                            Image(systemName: "circle.fill").foregroundStyle(Theme.cyan)
                        }
                    }
                    .padding(14)
                    .background(choiceBackground(choiceIndex), in: RoundedRectangle(cornerRadius: 14, style: .continuous))
                }
                .buttonStyle(.plain)
            }

            if revealed {
                Text(question.explanation)
                    .font(.subheadline)
                    .foregroundStyle(.secondary)
                    .academyCard()
            }

            Spacer()

            Button(revealed ? (index == lesson.quiz.count - 1 ? "See results" : "Next question") : "Check answer") {
                if revealed {
                    advance()
                } else {
                    reveal()
                }
            }
            .buttonStyle(.borderedProminent)
            .controlSize(.large)
            .disabled(!revealed && selected == nil)
            .frame(maxWidth: .infinity)
        }
        .padding(20)
    }

    private func choiceBackground(_ choiceIndex: Int) -> Color {
        if revealed {
            if choiceIndex == question.answerIndex { return Theme.mint.opacity(0.18) }
            if choiceIndex == selected { return Theme.coral.opacity(0.16) }
        } else if selected == choiceIndex {
            return Theme.cyan.opacity(0.16)
        }
        return Theme.card
    }

    private func reveal() {
        guard let selected else { return }
        revealed = true
        if selected == question.answerIndex {
            correctCount += 1
        } else {
            missedIDs.append(question.id)
        }
    }

    private func advance() {
        if index == lesson.quiz.count - 1 {
            let score = QuizScoring.score(correct: correctCount, total: lesson.quiz.count)
            store.recordQuiz(lessonID: lesson.id, score: score, missedIDs: missedIDs, minutes: lesson.minutes)
            finished = true
        } else {
            index += 1
            selected = nil
            revealed = false
        }
    }

    private func reset() {
        index = 0
        selected = nil
        revealed = false
        correctCount = 0
        missedIDs = []
        finished = false
    }
}

struct QuizResultView: View {
    let lesson: Lesson
    let curriculum: Curriculum
    let score: Int
    let correctCount: Int
    let total: Int
    let missedIDs: [String]
    let onRetake: () -> Void
    @Environment(ProgressStore.self) private var store
    @Environment(\.dismiss) private var dismiss

    var body: some View {
        ScrollView {
            VStack(spacing: 18) {
                Image(systemName: QuizScoring.passed(score) ? "trophy.fill" : "arrow.clockwise.circle.fill")
                    .font(.system(size: 56))
                    .foregroundStyle(QuizScoring.passed(score) ? Theme.gold : Theme.coral)
                    .padding(.top, 24)
                Text("\(score)%")
                    .font(.system(size: 48, weight: .bold))
                Text("\(correctCount) of \(total) correct")
                    .foregroundStyle(.secondary)
                Text(QuizScoring.passed(score) ? "Lesson passed. The next step on the path is unlocked." : "Score 70% or higher to unlock the next lesson.")
                    .multilineTextAlignment(.center)
                    .padding(.horizontal)

                if !missedIDs.isEmpty {
                    VStack(alignment: .leading, spacing: 8) {
                        Text("Review these ideas")
                            .font(.headline)
                        ForEach(lesson.quiz.filter { missedIDs.contains($0.id) }) { question in
                            Text("• \(question.prompt)")
                                .font(.subheadline)
                        }
                    }
                    .academyCard()
                }

                Button("Retake quiz", action: onRetake)
                    .buttonStyle(.bordered)
                    .controlSize(.large)

                if let next = nextLesson, QuizScoring.passed(score) {
                    NavigationLink("Next lesson") {
                        LessonView(lesson: next, curriculum: curriculum)
                            .id(next.id)
                    }
                    .buttonStyle(.borderedProminent)
                    .controlSize(.large)
                }

                Button("Done") {
                    dismiss()
                }
                .buttonStyle(.bordered)
                .controlSize(.large)
            }
            .frame(maxWidth: .infinity)
            .padding(20)
        }
    }

    private var nextLesson: Lesson? {
        let ordered = curriculum.modules.flatMap(\.lessons)
        guard let current = ordered.firstIndex(where: { $0.id == lesson.id }), current + 1 < ordered.count else {
            return nil
        }
        return ordered[current + 1]
    }
}
