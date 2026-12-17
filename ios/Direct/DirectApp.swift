import SwiftUI

@main
struct DirectApp: App {
    var body: some Scene {
        WindowGroup { InboxLauncher() }
    }
}

private struct InboxLauncher: View {
    private static let inbox = URL(string: "https://www.instagram.com/direct/inbox/")!
    @Environment(\.openURL) private var openURL
    @State private var opened = false
    @State private var failed = false

    var body: some View {
        VStack(spacing: 16) {
            Spacer()
            Image("Plane")
                .resizable()
                .scaledToFit()
                .frame(width: 100, height: 100)
                .background(.white, in: RoundedRectangle(cornerRadius: 24))
                .accessibilityHidden(true)
            Text("Direct").font(.largeTitle.bold())
            Text("Open your messages in Instagram or your browser.")
                .font(.body)
                .foregroundStyle(.secondary)
                .frame(maxWidth: 280)
            Spacer()
            if failed {
                Text("Couldn’t open the inbox. Try this link in Safari.")
                Text(Self.inbox.absoluteString).font(.footnote).textSelection(.enabled)
            }
            Button(action: launch) {
                Text("Open inbox").bold().frame(maxWidth: .infinity, minHeight: 34)
            }
            .buttonStyle(.borderedProminent)
            .tint(Color(red: 0.18, green: 0.27, blue: 0.39))
        }
        .multilineTextAlignment(.center)
        .padding(28)
        .onAppear {
            // Do not reopen Instagram when the user switches back to this app.
            guard !opened else { return }
            opened = true
            launch()
        }
    }

    private func launch() {
        failed = false
        openURL(Self.inbox) { accepted in failed = !accepted }
    }
}
