import SwiftUI

struct OnboardingView: View {
    @Environment(ProgressStore.self) private var store
    @State private var name = ""
    @State private var goal = 20
    @State private var page = 0

    var body: some View {
        VStack(spacing: 0) {
            TabView(selection: $page) {
                welcomePage.tag(0)
                pathPage.tag(1)
                setupPage.tag(2)
            }
            .tabViewStyle(.page(indexDisplayMode: .always))

            Button(page == 2 ? "Start training" : "Continue") {
                if page < 2 {
                    withAnimation { page += 1 }
                } else {
                    store.completeOnboarding(name: name, dailyGoalMinutes: goal)
                }
            }
            .buttonStyle(.borderedProminent)
            .controlSize(.large)
            .padding(.horizontal, 24)
            .padding(.bottom, 28)
        }
        .background(Theme.canvas.ignoresSafeArea())
    }

    private var welcomePage: some View {
        VStack(spacing: 18) {
            Spacer()
            Image(systemName: "brain.head.profile")
                .font(.system(size: 64))
                .foregroundStyle(Theme.cyan)
            Text("AI Engineer Academy")
                .font(.largeTitle.bold())
                .multilineTextAlignment(.center)
            Text("A full training path from zero to hero: foundations, machine learning, LLMs, agents, and production systems, with quizzes after every lesson.")
                .font(.body)
                .foregroundStyle(.secondary)
                .multilineTextAlignment(.center)
                .padding(.horizontal, 28)
            Spacer()
        }
    }

    private var pathPage: some View {
        VStack(alignment: .leading, spacing: 16) {
            Spacer()
            Text("How the path works")
                .font(.largeTitle.bold())
            labeled("1", "Read a lesson written for working engineers.")
            labeled("2", "Pass the quiz at 70% or higher to unlock the next lesson.")
            labeled("3", "Review missed questions until the idea sticks.")
            labeled("4", "Finish the capstone and earn the Hero rank.")
            Spacer()
        }
        .padding(.horizontal, 28)
    }

    private var setupPage: some View {
        VStack(alignment: .leading, spacing: 18) {
            Spacer()
            Text("Set your pace")
                .font(.largeTitle.bold())
            TextField("Your name", text: $name)
                .textFieldStyle(.roundedBorder)
            Text("Daily goal")
                .font(.headline)
            Picker("Daily goal", selection: $goal) {
                Text("10 min").tag(10)
                Text("20 min").tag(20)
                Text("35 min").tag(35)
                Text("50 min").tag(50)
            }
            .pickerStyle(.segmented)
            Text("You can change this later. Progress stays on this device.")
                .font(.footnote)
                .foregroundStyle(.secondary)
            Spacer()
        }
        .padding(.horizontal, 28)
    }

    private func labeled(_ number: String, _ text: String) -> some View {
        HStack(alignment: .top, spacing: 12) {
            Text(number)
                .font(.headline)
                .frame(width: 28, height: 28)
                .background(Theme.cyan.opacity(0.2), in: Circle())
            Text(text)
                .font(.body)
        }
    }
}
