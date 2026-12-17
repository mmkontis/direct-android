# Direct for iPhone

[Download Direct.shortcut](https://github.com/mmkontis/direct-android/releases/download/v8.1/Direct.shortcut) for the easiest setup. Open the file in **Files**, review the two actions in **Shortcuts**, then tap **Add Shortcut**. In the shortcut’s menu, choose **Add to Home Screen**. You can use the [paper plane icon](../assets/Direct.png).

The shortcut and the Swift app both open [Instagram Messages](https://www.instagram.com/direct/inbox/). iOS decides whether to use the Instagram app or your browser. Sign in with Instagram there. Instagram’s normal navigation is still available. Neither launcher asks for your password or reads your messages.

## Swift app

The app opens the inbox link on first launch. When you return to Direct, tap **Open inbox** to open it again.

1. Download and unzip the [Swift project](https://github.com/mmkontis/direct-android/releases/download/v8.1/Direct-iPhone-1.0-Swift.zip) on a Mac with Xcode.
2. Open `Direct.xcodeproj`. In **Signing & Capabilities**, select your own development team and a unique bundle identifier.
3. Choose your iPhone with iOS 16 or newer as the run destination and press **Run**.

The [unsigned IPA](https://github.com/mmkontis/direct-android/releases/download/v8.1/Direct-Launcher-1.0-unsigned.ipa) is for developers with their own signing and provisioning setup. Tapping the IPA in Safari will not install it. See [Apple’s device deployment instructions](https://developer.apple.com/documentation/xcode/distributing-your-app-for-beta-testing-and-releases/).

## Rebuild the shareable shortcut

Run the following on macOS. The [generator](shortcut.py) creates a URL action and an Open URLs action. The [signing command](https://support.apple.com/guide/shortcuts-mac/apd455c82f02/mac) sends the shortcut to Apple for validation.

```sh
mkdir -p unsigned
python3 shortcut.py unsigned/Direct.shortcut
shortcuts sign --mode anyone --input unsigned/Direct.shortcut --output Direct.shortcut
```
