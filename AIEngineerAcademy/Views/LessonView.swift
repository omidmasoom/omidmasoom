import SwiftUI

struct LessonView: View {
    let lesson: Lesson
    let curriculum: Curriculum
    @Environment(ProgressStore.self) private var store
    @State private var showQuiz = false

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 20) {
                VStack(alignment: .leading, spacing: 8) {
                    Text(CurriculumStore.module(containing: lesson.id, in: curriculum)?.title ?? "Lesson")
                        .font(.caption.weight(.semibold))
                        .foregroundStyle(Theme.cyan)
                    Text(lesson.title)
                        .font(.largeTitle.bold())
                    Text("\(lesson.minutes) min read · quiz unlocks the next lesson")
                        .foregroundStyle(.secondary)
                }

                VStack(alignment: .leading, spacing: 8) {
                    Text("You will be able to")
                        .font(.headline)
                    ForEach(lesson.objectives, id: \.self) { objective in
                        Label(objective, systemImage: "checkmark.circle")
                    }
                }
                .academyCard()

                ForEach(Array(lesson.sections.enumerated()), id: \.offset) { _, section in
                    VStack(alignment: .leading, spacing: 10) {
                        Text(section.heading)
                            .font(.title3.bold())
                        Text(section.body)
                            .font(.body)
                            .lineSpacing(4)
                        if let code = section.code, !code.isEmpty {
                            ScrollView(.horizontal, showsIndicators: false) {
                                Text(code)
                                    .font(.system(.footnote, design: .monospaced))
                                    .padding(12)
                            }
                            .background(Theme.navy, in: RoundedRectangle(cornerRadius: 12, style: .continuous))
                            .foregroundStyle(Color.white)
                        }
                    }
                }

                VStack(alignment: .leading, spacing: 8) {
                    Text("Takeaways")
                        .font(.headline)
                    ForEach(lesson.takeaways, id: \.self) { item in
                        Label(item, systemImage: "star.fill")
                            .foregroundStyle(.primary)
                    }
                }
                .academyCard()

                let progress = store.progress(for: lesson.id)
                if progress.attempts > 0 {
                    Text("Best quiz score: \(progress.bestScore)% · \(progress.passed ? "Passed" : "Keep going, 70% unlocks the next lesson")")
                        .font(.subheadline)
                        .foregroundStyle(progress.passed ? Theme.mint : Theme.coral)
                }

            }
            .padding(20)
            .padding(.bottom, 12)
        }
        .background(Theme.canvas.ignoresSafeArea())
        .navigationTitle("Lesson")
        .navigationBarTitleDisplayMode(.inline)
        .toolbarBackground(.visible, for: .navigationBar)
        .toolbar(.hidden, for: .tabBar)
        .toolbar {
            ToolbarItem(placement: .topBarTrailing) {
                Button {
                    store.toggleBookmark(lesson.id)
                } label: {
                    Image(systemName: store.isBookmarked(lesson.id) ? "bookmark.fill" : "bookmark")
                }
            }
        }
        .safeAreaInset(edge: .bottom) {
            let progress = store.progress(for: lesson.id)
            let unlocked = store.isLessonUnlocked(lesson, in: curriculum)
            Group {
                if unlocked {
                    Button {
                        store.markLessonRead(lesson.id, minutes: lesson.minutes)
                        showQuiz = true
                    } label: {
                        Text(progress.passed ? "Retake quiz" : "Start quiz")
                            .frame(maxWidth: .infinity)
                    }
                    .buttonStyle(.borderedProminent)
                    .controlSize(.large)
                } else {
                    Label("Pass the previous quiz to unlock this lesson", systemImage: "lock.fill")
                        .font(.subheadline.weight(.semibold))
                        .frame(maxWidth: .infinity)
                        .padding(.vertical, 8)
                }
            }
            .padding(.horizontal, 20)
            .padding(.vertical, 10)
            .background(.bar)
        }
        .navigationDestination(isPresented: $showQuiz) {
            QuizView(lesson: lesson, curriculum: curriculum)
                .id(lesson.id)
        }
        .id(lesson.id)
    }
}
