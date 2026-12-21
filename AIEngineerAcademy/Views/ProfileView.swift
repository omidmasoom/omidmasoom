import SwiftUI

struct ProfileView: View {
    let curriculum: Curriculum
    @Environment(ProgressStore.self) private var store
    @State private var confirmReset = false

    var body: some View {
        NavigationStack {
            List {
                Section("Learner") {
                    LabeledContent("Name", value: store.profile.displayName)
                    LabeledContent("Rank", value: Rank.from(progress: store.overallProgress(in: curriculum)).rawValue)
                    LabeledContent("Lessons passed", value: "\(store.completedLessonCount(in: curriculum)) of \(store.totalLessonCount(in: curriculum))")
                    LabeledContent("Streak", value: store.profile.streakDays == 1 ? "1 day" : "\(store.profile.streakDays) days")
                    LabeledContent("Time studied", value: "\(store.profile.totalMinutesStudied) min")
                }

                Section("Bookmarks") {
                    let bookmarks = store.profile.bookmarkedLessonIDs.compactMap { CurriculumStore.lesson(id: $0, in: curriculum) }
                    if bookmarks.isEmpty {
                        Text("Bookmark a lesson from the reader.")
                            .foregroundStyle(.secondary)
                    } else {
                        ForEach(bookmarks) { lesson in
                            NavigationLink(lesson.title) {
                                LessonView(lesson: lesson, curriculum: curriculum)
                            }
                        }
                    }
                }

                Section("Ranks") {
                    ForEach(Rank.allCases, id: \.self) { rank in
                        HStack {
                            Text(rank.rawValue)
                            Spacer()
                            if rank == Rank.from(progress: store.overallProgress(in: curriculum)) {
                                Text("Current").foregroundStyle(Theme.cyan)
                            }
                        }
                    }
                }

                Section {
                    Button("Reset progress", role: .destructive) {
                        confirmReset = true
                    }
                } footer: {
                    Text("Progress is stored on this device only. Resetting clears scores, streak, and bookmarks.")
                }
            }
            .navigationTitle("Profile")
            .confirmationDialog("Reset all training progress?", isPresented: $confirmReset, titleVisibility: .visible) {
                Button("Reset progress", role: .destructive) {
                    store.resetAll()
                }
            }
        }
    }
}
