import SwiftUI

struct RootView: View {
    let curriculum: Curriculum
    @Environment(ProgressStore.self) private var store

    var body: some View {
        Group {
            if store.profile.completedOnboarding {
                MainTabView(curriculum: curriculum)
            } else {
                OnboardingView()
            }
        }
        .tint(Theme.cyan)
    }
}

struct MainTabView: View {
    let curriculum: Curriculum

    var body: some View {
        TabView {
            HomeView(curriculum: curriculum)
                .tabItem { Label("Home", systemImage: "house.fill") }
            PathView(curriculum: curriculum)
                .tabItem { Label("Path", systemImage: "point.topleft.down.to.point.bottomright.curvepath") }
            ReviewView(curriculum: curriculum)
                .tabItem { Label("Review", systemImage: "arrow.counterclockwise") }
            ProfileView(curriculum: curriculum)
                .tabItem { Label("Profile", systemImage: "person.crop.circle") }
        }
    }
}
