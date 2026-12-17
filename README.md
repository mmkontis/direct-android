<p align="center">
  <img src="assets/Direct.png" width="84" alt="">
</p>
<h1 align="center">Direct</h1>
<p align="center"><strong>Go straight to your Instagram messages.</strong></p>
<p align="center">
  <a href="https://github.com/mmkontis/direct-android/releases/download/v8.1/Direct-8.1.apk"><img src="assets/android.png" width="242" alt="Download Direct 8.1 APK for Android 9 or newer, ARM64"></a>
  <a href="https://github.com/mmkontis/direct-android/releases/download/v8.1/Direct.shortcut"><img src="assets/iphone.png" width="242" alt="Get the Direct shortcut for iPhone"></a>
</p>
<p align="center">
  <a href="https://github.com/mmkontis/direct-android/releases/tag/v8.1">Release notes</a> ·
  <a href="https://github.com/mmkontis/direct-android/releases/download/v8.1/SHA256SUMS.txt">Checksums</a> ·
  <a href="https://github.com/mmkontis/direct-android/releases/tag/android-archive">Older builds</a>
</p>

## Install on Android

1. On your phone, [download Direct 8.1](https://github.com/mmkontis/direct-android/releases/download/v8.1/Direct-8.1.apk) (171 MB). You need Android 9 or newer on an ARM64 device.
2. Open **Downloads**, tap **Direct-8.1.apk** and review the Android prompt. If you trust the file, choose **Install**. Keep the official Instagram app installed.
3. Open **Direct** and sign in separately. You’ll see a white paper plane on your home screen.

Direct is an unofficial, independently signed build. It opens on Messages, keeps the main tabs out of view and exits the inbox when you press Back. Friends can still send you videos. Sign-in, notifications and some features may vary by device and account. [Check the package and build details](android/).

## Install on iPhone

1. [Download the Direct shortcut](https://github.com/mmkontis/direct-android/releases/download/v8.1/Direct.shortcut). Open the file in **Files**, review the two actions and tap **Add Shortcut**.
2. In **Shortcuts**, open the menu for **Direct** and choose **Add to Home Screen**. You can use the [white paper plane](assets/Direct.png) as the icon.

The shortcut opens your inbox in Instagram or your browser. Instagram’s usual tabs remain available on iPhone. The [Swift app](ios/) opens the same link and requires your own signing setup.

## See the Android layout

You open Instagram to reply to a friend. A few minutes later, you’re watching someone eat a $1,000 burger. Direct opens at the conversation list.

![Illustration comparing an Instagram Reel with the Direct inbox.](screens/before-after.png)

[Full-screen Reel](screens/reels-before.png) · [Direct inbox](screens/inbox-after.png) · [52-second demo project](motion/)

### More room for conversations

Without Notes and the bottom tabs, three more conversations fit on this example screen. Blue dots still mark unread chats.

![The same fictional inbox shows six full conversations in Instagram and nine in Direct.](screens/inbox.png)

[Instagram inbox](screens/inbox-before.png) · [Direct inbox](screens/inbox-after.png)

### Chat details

Tap a photo in the inbox to open a conversation. Tap the name in a chat for files, links and conversation settings.

![Direct keeps Search, Mute, Add, files and shared media while removing the Profile button.](screens/details.png)

[Instagram details](screens/details-before.png) · [Direct details](screens/details-after.png)

## Other downloads

| Download | What it does |
| --- | --- |
| [DM Inbox 1.1 APK](https://github.com/mmkontis/direct-android/releases/download/v8.1/DM-Inbox-1.1.apk) | Opens Messages in your existing Instagram app. Android 9 or newer. No permissions required. |
| [DM Inbox 2.3 APK](https://github.com/mmkontis/direct-android/releases/download/v8.1/DM-Inbox-2.3.apk) | Covers tabs and Notes in supported Instagram layouts. Android 14 or newer. Requires [Accessibility access](android/focus/). |
| [Swift project](https://github.com/mmkontis/direct-android/releases/download/v8.1/Direct-iPhone-1.0-Swift.zip) · [Unsigned IPA](https://github.com/mmkontis/direct-android/releases/download/v8.1/Direct-Launcher-1.0-unsigned.ipa) | For developers building or signing the iPhone launcher. The IPA requires signing before installation. |
| [Direct 8.1 customization source](https://github.com/mmkontis/direct-android/releases/download/v8.1/Direct-8.1-source.zip) · [Icon source](android/icon/) | Android customization scripts, tests and the launcher artwork. |

Choose one DM Inbox edition. They share a package name. Neither is required for Direct 8.1.

<details>
<summary>About the mockups and how to recreate them</summary>

The static mockups use AI-generated people, photos and a burger Reel. The names, handles, messages and counts are fictional. No private inbox screenshots were used. Instagram’s opening screen depends on previous activity and version. The [demo project](motion/) uses excerpts from [three real Reels](motion/SOURCES.md).

Install Python 3.9 or later and the librsvg command line tool `rsvg-convert`. Run the following in the project directory.

```sh
python3 render.py
```

[The drawing script](render.py) uses inline SVG and the JPEGs in [assets](assets/). It reads no account or phone data and makes no network requests. Change `CHATS` to customize the examples. Font metrics may vary by system.

</details>

This project is independent of Instagram and Meta.
