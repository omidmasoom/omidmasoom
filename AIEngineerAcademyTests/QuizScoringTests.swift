import XCTest
@testable import AIEngineerAcademy

final class QuizScoringTests: XCTestCase {
    func testScoreRoundsToNearestPercent() {
        XCTAssertEqual(QuizScoring.score(correct: 4, total: 5), 80)
        XCTAssertEqual(QuizScoring.score(correct: 3, total: 5), 60)
        XCTAssertEqual(QuizScoring.score(correct: 0, total: 0), 0)
    }

    func testPassingThreshold() {
        XCTAssertTrue(QuizScoring.passed(70))
        XCTAssertTrue(QuizScoring.passed(100))
        XCTAssertFalse(QuizScoring.passed(69))
    }

    func testCurriculumLoadsAndUnlocksSequentially() throws {
        let bundle = Bundle(for: QuizScoringTests.self)
        let url = bundle.url(forResource: "curriculum", withExtension: "json")
            ?? Bundle.main.url(forResource: "curriculum", withExtension: "json")
        let curriculumURL = try XCTUnwrap(
            url ?? URL(fileURLWithPath: #filePath)
                .deletingLastPathComponent()
                .deletingLastPathComponent()
                .appendingPathComponent("AIEngineerAcademy/Data/curriculum.json")
        )
        let data = try Data(contentsOf: curriculumURL)
        let curriculum = try JSONDecoder().decode(Curriculum.self, from: data)

        XCTAssertEqual(curriculum.modules.count, 8)
        let lessons = curriculum.modules.flatMap(\.lessons)
        XCTAssertEqual(lessons.count, 24)
        XCTAssertTrue(lessons.allSatisfy { $0.quiz.count == 5 })
        XCTAssertTrue(lessons.allSatisfy { lesson in
            lesson.quiz.allSatisfy { $0.answerIndex >= 0 && $0.answerIndex < $0.choices.count }
        })

        let defaults = UserDefaults(suiteName: "academy.tests.\(UUID().uuidString)")!
        let store = ProgressStore(defaults: defaults)
        XCTAssertTrue(store.isLessonUnlocked(lessons[0], in: curriculum))
        XCTAssertFalse(store.isLessonUnlocked(lessons[1], in: curriculum))

        store.recordQuiz(lessonID: lessons[0].id, score: 80, missedIDs: [], minutes: 10)
        XCTAssertTrue(store.isLessonUnlocked(lessons[1], in: curriculum))
        XCTAssertEqual(store.completedLessonCount(in: curriculum), 1)
    }
}
