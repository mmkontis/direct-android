#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sdk="${ANDROID_HOME:-$HOME/Library/Android/sdk}"
if [[ ! -x "$sdk/build-tools/35.0.0/aapt2" ]]; then sdk="$HOME/Library/Android/sdk"; fi
tools="$sdk/build-tools/35.0.0"
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
javac --release 11 -d "$out" src/Layout.java tests/LayoutTest.java
java -ea -cp "$out" co.local.dminbox.LayoutTest
"$tools/apksigner" verify DM-Inbox.apk
"$tools/zipalign" -c 4 DM-Inbox.apk
[[ "$("$tools/aapt" dump permissions DM-Inbox.apk)" = "package: co.local.dminbox" ]]
"$tools/aapt" dump xmltree DM-Inbox.apk res/xml/focus.xml > "$out/focus"
grep 'packageNames' "$out/focus" | grep -q '"com.instagram.android"'
grep 'canPerformGestures' "$out/focus" | grep -q '0x0$'
if grep -E 'getText\(|getContentDescription\(|performAction\(|dispatchGesture\(|android.webkit|java.net|android.util.Log|android.database|SharedPreferences' src/*.java; then exit 1; fi
echo 'APK signature, alignment, package scope and source checks passed'
shasum -a 256 DM-Inbox.apk
