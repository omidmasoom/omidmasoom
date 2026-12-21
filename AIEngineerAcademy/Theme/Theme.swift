import SwiftUI

enum Theme {
    static let navy = Color(red: 0.07, green: 0.11, blue: 0.20)
    static let ink = Color(red: 0.10, green: 0.14, blue: 0.24)
    static let cyan = Color(red: 0.22, green: 0.78, blue: 0.86)
    static let gold = Color(red: 0.93, green: 0.74, blue: 0.32)
    static let mint = Color(red: 0.35, green: 0.82, blue: 0.62)
    static let coral = Color(red: 0.95, green: 0.45, blue: 0.42)
    static let card = Color(.secondarySystemBackground)
    static let canvas = Color(.systemGroupedBackground)

    static func moduleTint(_ index: Int) -> Color {
        let palette: [Color] = [cyan, gold, mint, coral, Color.indigo, Color.teal, Color.orange, Color.purple]
        return palette[index % palette.count]
    }
}

struct CardBackground: ViewModifier {
    func body(content: Content) -> some View {
        content
            .padding(16)
            .background(Theme.card, in: RoundedRectangle(cornerRadius: 18, style: .continuous))
    }
}

extension View {
    func academyCard() -> some View {
        modifier(CardBackground())
    }
}
