import Foundation

enum CurriculumStore {
    static let shared: Curriculum = load()

    static func load(bundle: Bundle = .main) -> Curriculum {
        guard let url = bundle.url(forResource: "curriculum", withExtension: "json") else {
            assertionFailure("curriculum.json is missing from the app bundle")
            return Curriculum(title: "AI Engineer Academy", subtitle: "Zero to Hero", modules: [])
        }
        do {
            let data = try Data(contentsOf: url)
            return try JSONDecoder().decode(Curriculum.self, from: data)
        } catch {
            assertionFailure("Failed to decode curriculum: \(error)")
            return Curriculum(title: "AI Engineer Academy", subtitle: "Zero to Hero", modules: [])
        }
    }

    static func lesson(id: String, in curriculum: Curriculum = shared) -> Lesson? {
        curriculum.modules.flatMap(\.lessons).first { $0.id == id }
    }

    static func module(containing lessonID: String, in curriculum: Curriculum = shared) -> Module? {
        curriculum.modules.first { module in
            module.lessons.contains { $0.id == lessonID }
        }
    }

    static func search(_ query: String, in curriculum: Curriculum = shared) -> [Lesson] {
        let needle = query.trimmingCharacters(in: .whitespacesAndNewlines).lowercased()
        guard !needle.isEmpty else { return [] }
        return curriculum.modules.flatMap(\.lessons).filter { lesson in
            lesson.title.lowercased().contains(needle)
                || lesson.objectives.joined(separator: " ").lowercased().contains(needle)
                || lesson.takeaways.joined(separator: " ").lowercased().contains(needle)
                || lesson.sections.contains { section in
                    section.heading.lowercased().contains(needle) || section.body.lowercased().contains(needle)
                }
        }
    }
}
