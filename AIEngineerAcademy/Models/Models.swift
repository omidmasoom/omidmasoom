import Foundation

struct Curriculum: Codable, Hashable {
    let title: String
    let subtitle: String
    let modules: [Module]
}

struct Module: Codable, Identifiable, Hashable {
    let id: String
    let title: String
    let level: String
    let summary: String
    let symbol: String
    let lessons: [Lesson]
}

struct Lesson: Codable, Identifiable, Hashable {
    let id: String
    let title: String
    let minutes: Int
    let objectives: [String]
    let sections: [LessonSection]
    let takeaways: [String]
    let quiz: [QuizQuestion]
}

struct LessonSection: Codable, Hashable {
    let heading: String
    let body: String
    let code: String?
}

struct QuizQuestion: Codable, Identifiable, Hashable {
    let id: String
    let prompt: String
    let choices: [String]
    let answerIndex: Int
    let explanation: String
}

struct LessonProgress: Codable, Hashable {
    var readCompleted: Bool
    var bestScore: Int
    var attempts: Int
    var lastAttemptAt: Date?
    var missedQuestionIDs: [String]

    static let empty = LessonProgress(
        readCompleted: false,
        bestScore: 0,
        attempts: 0,
        lastAttemptAt: nil,
        missedQuestionIDs: []
    )

    var passed: Bool { bestScore >= ProgressStore.passingScore }
}

struct LearnerProfile: Codable, Hashable {
    var displayName: String
    var dailyGoalMinutes: Int
    var completedOnboarding: Bool
    var streakDays: Int
    var lastStudyDay: String?
    var minutesStudiedToday: Int
    var totalMinutesStudied: Int
    var bookmarkedLessonIDs: [String]
    var lessonProgress: [String: LessonProgress]

    static let `default` = LearnerProfile(
        displayName: "Engineer",
        dailyGoalMinutes: 20,
        completedOnboarding: false,
        streakDays: 0,
        lastStudyDay: nil,
        minutesStudiedToday: 0,
        totalMinutesStudied: 0,
        bookmarkedLessonIDs: [],
        lessonProgress: [:]
    )
}

enum Rank: String, CaseIterable {
    case zero = "Zero"
    case apprentice = "Apprentice"
    case builder = "Builder"
    case practitioner = "Practitioner"
    case specialist = "Specialist"
    case hero = "Hero"

    static func from(progress: Double) -> Rank {
        switch progress {
        case 1.0...: return .hero
        case 0.8..<1.0: return .specialist
        case 0.55..<0.8: return .practitioner
        case 0.3..<0.55: return .builder
        case 0.08..<0.3: return .apprentice
        default: return .zero
        }
    }
}
