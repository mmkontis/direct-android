#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sdk="${ANDROID_HOME:-$HOME/Library/Android/sdk}"
if [[ ! -x "$sdk/build-tools/35.0.0/aapt2" ]]; then sdk="$HOME/Library/Android/sdk"; fi
tools="$sdk/build-tools/35.0.0"
"$tools/apksigner" verify DM-Inbox.apk
"$tools/zipalign" -c 4 DM-Inbox.apk
permissions=$("$tools/aapt" dump permissions DM-Inbox.apk)
[[ "$permissions" = "package: co.local.dminbox" ]]
badging=$("$tools/aapt" dump badging DM-Inbox.apk)
grep -q "^launchable-activity: name='co.local.dminbox.LaunchActivity'" <<<"$badging"
dexstrings=$(unzip -p DM-Inbox.apk classes.dex | strings)
grep -q 'instagram://direct-inbox' <<<"$dexstrings"
grep -q 'com.instagram.android' <<<"$dexstrings"
if grep -Eq 'android/webkit|https?://|co.local.messageinbox' <<<"$dexstrings"; then exit 1; fi
printf 'Verified signature, alignment, package, empty permission list and native Instagram route.\n'
shasum -a 256 DM-Inbox.apk
