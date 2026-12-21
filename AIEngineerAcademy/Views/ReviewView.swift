import SwiftUI

struct ReviewView: View {
    let curriculum: Curriculum
    @Environment(ProgressStore.self) private var store

    var body: some View {
        NavigationStack {
            List {
                let missed = store.missedQuestions(in: curriculum)
                if missed.isEmpty {
                    ContentUnavailableView(
                        "Nothing to review",
                        systemImage: "checkmark.seal",
                        description: Text("Missed quiz questions land here so you can restudy the exact idea.")
                    )
                } else {
                    ForEach(missed, id: \.1.id) { lesson, question in
                        NavigationLink {
                            LessonView(lesson: lesson, curriculum: curriculum)
                        } label: {
                            VStack(alignment: .leading, spacing: 6) {
                                Text(question.prompt)
                                    .font(.subheadline.weight(.semibold))
                                Text(lesson.title)
                                    .font(.caption)
                                    .foregroundStyle(.secondary)
                                Text(question.explanation)
                                    .font(.caption)
                                    .foregroundStyle(.secondary)
                            }
                            .padding(.vertical, 4)
                        }
                    }
                }
            }
            .navigationTitle("Review")
        }
    }
}

struct SearchView: View {
    let curriculum: Curriculum
    @Environment(ProgressStore.self) private var store
    @State private var query = ""

    var body: some View {
        List(CurriculumStore.search(query, in: curriculum)) { lesson in
            let unlocked = store.isLessonUnlocked(lesson, in: curriculum)
            NavigationLink {
                LessonView(lesson: lesson, curriculum: curriculum)
            } label: {
                HStack {
                    Text(lesson.title)
                    Spacer()
                    if !unlocked {
                        Image(systemName: "lock.fill")
                            .foregroundStyle(.secondary)
                    }
                }
            }
        }
        .navigationTitle("Search")
        .toolbar(.hidden, for: .tabBar)
        .searchable(text: $query, prompt: "Lessons, topics, takeaways")
        .overlay {
            if query.isEmpty {
                ContentUnavailableView("Search the curriculum", systemImage: "magnifyingglass", description: Text("Find RAG, evaluation, transformers, MLOps, and more."))
            } else if CurriculumStore.search(query, in: curriculum).isEmpty {
                ContentUnavailableView.search(text: query)
            }
        }
    }
}
