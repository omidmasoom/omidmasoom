import SwiftUI

struct HomeView: View {
    let curriculum: Curriculum
    @Environment(ProgressStore.self) private var store

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(alignment: .leading, spacing: 18) {
                    header
                    statsRow
                    continueCard
                    dailyGoal
                    moduleStrip
                }
                .padding(20)
            }
            .background(Theme.canvas.ignoresSafeArea())
            .navigationTitle("Academy")
            .toolbar {
                ToolbarItem(placement: .topBarTrailing) {
                    NavigationLink {
                        SearchView(curriculum: curriculum)
                    } label: {
                        Image(systemName: "magnifyingglass")
                    }
                }
            }
        }
    }

    private var header: some View {
        VStack(alignment: .leading, spacing: 6) {
            Text("Hello, \(store.profile.displayName)")
                .font(.title.bold())
            Text(curriculum.subtitle)
                .foregroundStyle(.secondary)
            Text(Rank.from(progress: store.overallProgress(in: curriculum)).rawValue)
                .font(.subheadline.weight(.semibold))
                .padding(.horizontal, 10)
                .padding(.vertical, 5)
                .background(Theme.gold.opacity(0.2), in: Capsule())
        }
    }

    private var statsRow: some View {
        HStack(spacing: 12) {
            stat("Streak", "\(store.profile.streakDays)d", "flame.fill", Theme.coral)
            stat("Passed", "\(store.completedLessonCount(in: curriculum))/\(store.totalLessonCount(in: curriculum))", "checkmark.seal.fill", Theme.mint)
            stat("Studied", "\(store.profile.totalMinutesStudied)m", "clock.fill", Theme.cyan)
        }
    }

    private func stat(_ title: String, _ value: String, _ symbol: String, _ color: Color) -> some View {
        VStack(alignment: .leading, spacing: 8) {
            Image(systemName: symbol).foregroundStyle(color)
            Text(value).font(.headline)
            Text(title).font(.caption).foregroundStyle(.secondary)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .academyCard()
    }

    @ViewBuilder
    private var continueCard: some View {
        if let lesson = store.nextLesson(in: curriculum) {
            NavigationLink {
                LessonView(lesson: lesson, curriculum: curriculum)
            } label: {
                VStack(alignment: .leading, spacing: 10) {
                    Text(store.progress(for: lesson.id).readCompleted ? "Continue quiz" : "Continue training")
                        .font(.caption.weight(.semibold))
                        .foregroundStyle(Theme.cyan)
                    Text(lesson.title)
                        .font(.title3.bold())
                        .foregroundStyle(.primary)
                    Text("\(lesson.minutes) min lesson · \(lesson.quiz.count) quiz questions")
                        .font(.subheadline)
                        .foregroundStyle(.secondary)
                }
                .frame(maxWidth: .infinity, alignment: .leading)
                .academyCard()
            }
            .buttonStyle(.plain)
        } else {
            VStack(alignment: .leading, spacing: 8) {
                Text("Hero track complete")
                    .font(.title3.bold())
                Text("You passed every lesson. Review missed questions or retake any quiz from the path.")
                    .foregroundStyle(.secondary)
            }
            .academyCard()
        }
    }

    private var dailyGoal: some View {
        let goal = max(store.profile.dailyGoalMinutes, 1)
        let done = min(store.profile.minutesStudiedToday, goal)
        return VStack(alignment: .leading, spacing: 10) {
            HStack {
                Text("Today's goal")
                    .font(.headline)
                Spacer()
                Text("\(store.profile.minutesStudiedToday)/\(goal) min")
                    .foregroundStyle(.secondary)
            }
            ProgressView(value: Double(done), total: Double(goal))
                .tint(Theme.cyan)
        }
        .academyCard()
    }

    private var moduleStrip: some View {
        VStack(alignment: .leading, spacing: 12) {
            Text("Zero to hero")
                .font(.headline)
            ForEach(Array(curriculum.modules.enumerated()), id: \.element.id) { index, module in
                NavigationLink {
                    ModuleDetailView(module: module, curriculum: curriculum, tint: Theme.moduleTint(index))
                } label: {
                    HStack(spacing: 12) {
                        Image(systemName: module.symbol)
                            .foregroundStyle(Theme.moduleTint(index))
                            .frame(width: 28)
                        VStack(alignment: .leading, spacing: 4) {
                            Text(module.title).foregroundStyle(.primary).font(.subheadline.weight(.semibold))
                            ProgressView(value: store.moduleProgress(module))
                                .tint(Theme.moduleTint(index))
                        }
                        Spacer()
                        Text("\(Int(store.moduleProgress(module) * 100))%")
                            .font(.caption)
                            .foregroundStyle(.secondary)
                    }
                    .academyCard()
                }
                .buttonStyle(.plain)
            }
        }
    }
}
