# DM Inbox 2.3

A native focus mode for the Instagram Android app. This local build is designed for the portrait layout of Instagram 457 on a Galaxy S21 Ultra with Android 15. Android 14 or newer is required. Instagram and Meta Direct stay intact.

## Setup

Open DM Inbox, choose Open Accessibility settings and go to Installed apps. Select DM Inbox. Review the Android warning before switching it on. Return to DM Inbox to start. Launching the app again resumes focus after a pause. To stop the service completely, switch it off under Accessibility or uninstall DM Inbox.

## What changes

While enabled, the service places opaque accessibility panels over Instagram in portrait mode. It replaces the bottom navigation with a Messages bar and a pause control. It covers the Notes carousel when the position and card layout match, and covers the floating quick snap preview when identified. Swiping can still change tabs. On detecting another selected tab, the service covers the window and offers a return to the inbox. This does not prevent Instagram from loading the underlying screen. The feed can appear briefly. Chats, search and other screens with no identified tab bar are left alone. It does not filter links, media shared in chats or every route to a story.

## Privacy and limitations

Android Accessibility grants broad screen access. Events are scoped to com.instagram.android. This app checks layout IDs, selection, visibility and bounds. It does not request internet access, inspect message text or descriptions, store chat data, perform clicks or inject gestures. Pause removes the covers until you reopen DM Inbox or the service restarts. Android still authorizes Accessibility while paused.

Layouts can vary between Instagram versions and accounts. Covers may be missing or misplaced if Instagram changes its controls, especially while scrolling, in landscape and in split screen. While covers are visible, the app checks every 100 milliseconds for a change of active window so it can remove them. They can linger briefly during a transition. Switch off the service in Settings if the controls do not respond as expected.

## Build and check

Run ./build.sh and ./check.sh with JDK 17, Android Platform 35, Android Build Tools 35.0.0, OpenSSL and zip. The build reuses the private key in ~/.android/dm-inbox, excluded from this archive. A new key cannot update the existing installation. Tests check the geometry rules, package signature, alignment, manifest, and source. Local Android service diagnostics show current mode, layout counts and geometry via adb shell dumpsys activity service co.local.dminbox/.FocusService. Test window placement on a phone after Android access is enabled.

## Device checks

Open DM Inbox with focus enabled. Confirm the search field and chat list remain accessible, the carousel and tab bar are covered and the bottom control can pause focus. Swipe to another tab and check that Return to messages works. Leave Instagram and confirm other apps have no covers. Return to DM Inbox and disable Accessibility to verify removal.
