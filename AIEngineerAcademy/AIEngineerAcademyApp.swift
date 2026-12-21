import SwiftUI

@main
struct AIEngineerAcademyApp: App {
    @State private var store = ProgressStore.shared
    private let curriculum = CurriculumStore.shared

    var body: some Scene {
        WindowGroup {
            RootView(curriculum: curriculum)
                .environment(store)
        }
    }
}
