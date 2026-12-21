import Foundation
import Observation

@Observable
final class ProgressStore {
    static let passingScore = 70
    static let shared = ProgressStore()

    private let defaults: UserDefaults
    private let storageKey = "ai.engineer.academy.profile"
    private let calendar = Calendar.current
    private let dayFormatter: DateFormatter = {
        let formatter = DateFormatter()
        formatter.calendar = Calendar.current
        formatter.locale = Locale(identifier: "en_US_POSIX")
        formatter.dateFormat = "yyyy-MM-dd"
        return formatter
    }()

    var profile: LearnerProfile {
        didSet { persist() }
    }

    init(defaults: UserDefaults = .standard) {
        self.defaults = defaults
        if let data = defaults.data(forKey: storageKey),
           let decoded = try? JSONDecoder().decode(LearnerProfile.self, from: data) {
            profile = decoded
        } else {
            profile = .default
        }
        refreshDayBoundary()
    }

    func completeOnboarding(name: String, dailyGoalMinutes: Int) {
        profile.displayName = name.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty ? "Engineer" : name
        profile.dailyGoalMinutes = dailyGoalMinutes
        profile.completedOnboarding = true
    }

    func progress(for lessonID: String) -> LessonProgress {
        profile.lessonProgress[lessonID] ?? .empty
    }

    func markLessonRead(_ lessonID: String, minutes: Int) {
        var item = progress(for: lessonID)
        item.readCompleted = true
        profile.lessonProgress[lessonID] = item
        recordStudy(minutes: max(1, minutes / 2))
    }

    func recordQuiz(lessonID: String, score: Int, missedIDs: [String], minutes: Int) {
        var item = progress(for: lessonID)
        item.attempts += 1
        item.bestScore = max(item.bestScore, score)
        item.lastAttemptAt = Date()
        item.missedQuestionIDs = missedIDs
        if score >= Self.passingScore {
            item.readCompleted = true
        }
        profile.lessonProgress[lessonID] = item
        recordStudy(minutes: max(2, minutes / 3))
    }

    func toggleBookmark(_ lessonID: String) {
        if let index = profile.bookmarkedLessonIDs.firstIndex(of: lessonID) {
            profile.bookmarkedLessonIDs.remove(at: index)
        } else {
            profile.bookmarkedLessonIDs.append(lessonID)
        }
    }

    func isBookmarked(_ lessonID: String) -> Bool {
        profile.bookmarkedLessonIDs.contains(lessonID)
    }

    func isLessonUnlocked(_ lesson: Lesson, in curriculum: Curriculum) -> Bool {
        let ordered = curriculum.modules.flatMap(\.lessons)
        guard let index = ordered.firstIndex(where: { $0.id == lesson.id }) else { return false }
        if index == 0 { return true }
        return progress(for: ordered[index - 1].id).passed
    }

    func nextLesson(in curriculum: Curriculum) -> Lesson? {
        curriculum.modules.flatMap(\.lessons).first { lesson in
            isLessonUnlocked(lesson, in: curriculum) && !progress(for: lesson.id).passed
        }
    }

    func completedLessonCount(in curriculum: Curriculum) -> Int {
        curriculum.modules.flatMap(\.lessons).filter { progress(for: $0.id).passed }.count
    }

    func totalLessonCount(in curriculum: Curriculum) -> Int {
        curriculum.modules.flatMap(\.lessons).count
    }

    func overallProgress(in curriculum: Curriculum) -> Double {
        let total = totalLessonCount(in: curriculum)
        guard total > 0 else { return 0 }
        return Double(completedLessonCount(in: curriculum)) / Double(total)
    }

    func moduleProgress(_ module: Module) -> Double {
        guard !module.lessons.isEmpty else { return 0 }
        let passed = module.lessons.filter { progress(for: $0.id).passed }.count
        return Double(passed) / Double(module.lessons.count)
    }

    func missedQuestions(in curriculum: Curriculum) -> [(Lesson, QuizQuestion)] {
        var results: [(Lesson, QuizQuestion)] = []
        for lesson in curriculum.modules.flatMap(\.lessons) {
            let missed = Set(progress(for: lesson.id).missedQuestionIDs)
            for question in lesson.quiz where missed.contains(question.id) {
                results.append((lesson, question))
            }
        }
        return results
    }

    func resetAll() {
        profile = .default
        profile.completedOnboarding = true
    }

    func refreshDayBoundary() {
        let today = dayFormatter.string(from: Date())
        if profile.lastStudyDay != today {
            profile.minutesStudiedToday = 0
        }
    }

    private func recordStudy(minutes: Int) {
        refreshDayBoundary()
        let today = dayFormatter.string(from: Date())
        if let last = profile.lastStudyDay, last != today {
            if let lastDate = dayFormatter.date(from: last),
               let yesterday = calendar.date(byAdding: .day, value: -1, to: Date()),
               calendar.isDate(lastDate, inSameDayAs: yesterday) {
                profile.streakDays += 1
            } else {
                profile.streakDays = 1
            }
        } else if profile.lastStudyDay == nil {
            profile.streakDays = 1
        }
        profile.lastStudyDay = today
        profile.minutesStudiedToday += minutes
        profile.totalMinutesStudied += minutes
    }

    private func persist() {
        if let data = try? JSONEncoder().encode(profile) {
            defaults.set(data, forKey: storageKey)
        }
    }
}

enum QuizScoring {
    static func score(correct: Int, total: Int) -> Int {
        guard total > 0 else { return 0 }
        return Int((Double(correct) / Double(total) * 100).rounded())
    }

    static func passed(_ score: Int) -> Bool {
        score >= ProgressStore.passingScore
    }
}
