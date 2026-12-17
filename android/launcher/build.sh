#!/bin/bash
set -euo pipefail
umask 077
cd "$(dirname "$0")"
sdk="${ANDROID_HOME:-$HOME/Library/Android/sdk}"
if [[ ! -x "$sdk/build-tools/35.0.0/aapt2" ]]; then sdk="$HOME/Library/Android/sdk"; fi
tools="$sdk/build-tools/35.0.0"
platform="$sdk/platforms/android-35/android.jar"
keydir="${DM_INBOX_KEY_DIR:-$HOME/.android/dm-inbox}"
mkdir -p "$keydir"
out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT
mkdir "$out/classes" "$out/dex"
"$tools/aapt2" compile --dir res -o "$out/resources.zip"
"$tools/aapt2" link -I "$platform" --manifest AndroidManifest.xml -o "$out/base.apk" "$out/resources.zip"
javac --release 11 -cp "$platform" -d "$out/classes" src/LaunchActivity.java
jar cf "$out/classes.jar" -C "$out/classes" .
"$tools/d8" --min-api 28 --lib "$platform" --output "$out/dex" "$out/classes.jar"
zip -qj "$out/base.apk" "$out/dex/classes.dex"
"$tools/zipalign" -f 4 "$out/base.apk" "$out/aligned.apk"
if [[ ! -e "$keydir/local.p12" && ! -e "$keydir/local.pass" ]]; then
    openssl rand -hex 32 > "$keydir/local.pass"
    keytool -genkeypair -storetype PKCS12 -keystore "$keydir/local.p12" -storepass:file "$keydir/local.pass" -keyalg RSA -keysize 3072 -validity 10000 -alias inbox -dname 'CN=DM Inbox Local'
fi
"$tools/apksigner" sign --ks "$keydir/local.p12" --ks-pass file:"$keydir/local.pass" --out "$out/DM-Inbox.apk" "$out/aligned.apk"
"$tools/apksigner" verify --verbose "$out/DM-Inbox.apk"
"$tools/aapt" dump permissions "$out/DM-Inbox.apk"
cp "$out/DM-Inbox.apk" DM-Inbox.apk
