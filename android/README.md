# Android builds

**[Download Direct](https://github.com/mmkontis/direct-android/releases/latest)** to get the current app. Only install one version at a time. You can keep the official Instagram app.

## Which app is this?

| Name on the phone | Package | How it works |
| --- | --- | --- |
| Direct | `co.local.inboxtest` | Independent installation with the main navigation set to Messages. |
| Inbox Test | `co.local.inboxtest` | Earlier versions of Direct. Installing one can replace Direct. |
| DM Inbox 1.1 | `co.local.dminbox` | [Launcher](launcher/). Asks Instagram to open Messages. No permissions required. |
| DM Inbox 2.3 | `co.local.dminbox` | [Focus mode](focus/). Covers parts of Instagram in portrait mode. Requires Android 14 or newer and Accessibility access. |

The two DM Inbox editions share a package name. To go back from 2.3 to 1.1, uninstall DM Inbox first. Removing DM Inbox leaves Instagram in place. Focus mode has broad screen access while enabled. Review the [service](focus/src/FocusService.java) before turning it on. Pause hides the covers. To revoke access, switch off DM Inbox in Android Accessibility settings.

## Build archive

[Earlier builds and customization sources](https://github.com/mmkontis/direct-android/releases/tag/android-archive) are for comparing versions. The first navigation experiment uses the same package name as Instagram and a different signature. It cannot update the official app. Keep Instagram installed and skip that experiment on your everyday phone.

Direct and Inbox Test keep the original Android version string `457.0.0.55.73`. Use the filename and SHA-256 to tell the builds apart. An APK signed by this project has a different signer from Meta. Some functionality may depend on the original package name, signature or optional app components. Login and messaging have not been verified across accounts and devices.

The versioned source ZIPs contain the customization code, tests and build notes for each stage. They exclude third-party inputs and private signing keys. Some historical scripts check the exact signed intermediate file from the previous step. A rebuild with a different key will produce different file hashes. The DM Inbox source directories above can be built independently.
