import SwiftUI

struct PathView: View {
    let curriculum: Curriculum
    @Environment(ProgressStore.self) private var store

    var body: some View {
        NavigationStack {
            List {
                Section {
                    VStack(alignment: .leading, spacing: 8) {
                        Text(curriculum.title).font(.title2.bold())
                        Text("Pass each quiz to unlock the next lesson. Rank: \(Rank.from(progress: store.overallProgress(in: curriculum)).rawValue)")
                            .foregroundStyle(.secondary)
                        ProgressView(value: store.overallProgress(in: curriculum))
                            .tint(Theme.cyan)
                    }
                    .padding(.vertical, 6)
                }

                ForEach(Array(curriculum.modules.enumerated()), id: \.element.id) { index, module in
                    Section {
                        ForEach(module.lessons) { lesson in
                            lessonRow(lesson, tint: Theme.moduleTint(index))
                        }
                    } header: {
                        Label("\(module.level) · \(module.title)", systemImage: module.symbol)
                    }
                }
            }
            .navigationTitle("Path")
        }
    }

    @ViewBuilder
    private func lessonRow(_ lesson: Lesson, tint: Color) -> some View {
        let unlocked = store.isLessonUnlocked(lesson, in: curriculum)
        let progress = store.progress(for: lesson.id)
        if unlocked {
            NavigationLink {
                LessonView(lesson: lesson, curriculum: curriculum)
            } label: {
                lessonLabel(lesson, progress: progress, locked: false, tint: tint)
            }
        } else {
            lessonLabel(lesson, progress: progress, locked: true, tint: tint)
                .foregroundStyle(.secondary)
        }
    }

    private func lessonLabel(_ lesson: Lesson, progress: LessonProgress, locked: Bool, tint: Color) -> some View {
        HStack(spacing: 12) {
            Image(systemName: locked ? "lock.fill" : (progress.passed ? "checkmark.circle.fill" : "circle"))
                .foregroundStyle(locked ? Color.secondary : (progress.passed ? Theme.mint : tint))
            VStack(alignment: .leading, spacing: 4) {
                Text(lesson.title)
                Text(locked ? "Pass the previous quiz to unlock" : "\(lesson.minutes) min · best \(progress.bestScore)%")
                    .font(.caption)
                    .foregroundStyle(.secondary)
            }
        }
        .padding(.vertical, 4)
    }
}

struct ModuleDetailView: View {
    let module: Module
    let curriculum: Curriculum
    let tint: Color
    @Environment(ProgressStore.self) private var store

    var body: some View {
        List {
            Section {
                Text(module.summary)
                    .foregroundStyle(.secondary)
            }
            ForEach(module.lessons) { lesson in
                let unlocked = store.isLessonUnlocked(lesson, in: curriculum)
                if unlocked {
                    NavigationLink(lesson.title) {
                        LessonView(lesson: lesson, curriculum: curriculum)
                    }
                } else {
                    Label(lesson.title, systemImage: "lock.fill")
                        .foregroundStyle(.secondary)
                }
            }
        }
        .navigationTitle(module.title)
        .toolbar(.hidden, for: .tabBar)
    }
}
