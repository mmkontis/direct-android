# DM Inbox

DM Inbox is a local Android launcher for Instagram messages. Tap the two chat bubbles to open the inbox in the installed Instagram app. Instagram controls what appears after the handoff, including account selection, sign in, chats and navigation. The rest of Instagram remains accessible.

DM Inbox uses Android's ACTION_VIEW with the fixed destination instagram://direct-inbox and the explicit package com.instagram.android. It has no WebView, browser fallback or login screen. It relies on Instagram to handle the link and display the native interface.

The launcher requests no Android permissions. It receives no credentials, chat content or notifications. It does not change Instagram or Meta Direct. Uninstall DM Inbox to remove just this launcher.

## Build and verification

Run ./build.sh and ./check.sh with JDK 17, Android SDK Platform 35, Android Build Tools 35.0.0, OpenSSL and zip. Set ANDROID_HOME if the SDK is outside the standard macOS location. The build signs with a local key in ~/.android/dm-inbox. Keep that folder private and reuse it for updates. The source archive excludes signing material. A new key on another machine produces a separate signature and cannot update an existing installation.

## Manual test

1. Open Instagram, return to its home tab, and go to the Android home screen.
2. Launch DM Inbox and check that Instagram displays the inbox with the Messages tab selected. Opening a conversation is unnecessary.
3. Repeat with Instagram closed. If Instagram opens its feed during startup, return to the home screen and tap DM Inbox again.
