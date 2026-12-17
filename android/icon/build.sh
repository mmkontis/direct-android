#!/bin/bash
# Apply the new icon to one of the original Direct builds and verify the result.
set -euo pipefail
umask 077
source_apk="${1:?Original APK path required}"
result="${2:?New output APK path required}"
[[ ! -e "$result" ]] || { echo "Choose a new output file" >&2; exit 1; }
case "$(shasum -a 256 "$source_apk" | cut -d' ' -f1)" in
  1223583f7b60116d91f31b7a25da58f2808784d60db170f641675c8e356306ce|5bf47ae387e9a81c53a02c32e4c1cc8809dca337909309171c4fbb965827f309|9a78f89e2ec33db3886f060d1d2d403a6567b8e8bbbd7a5388f7c19d6dbbe5e1) ;;
  *) echo "Unexpected input file" >&2; exit 1 ;;
esac
root="$(cd "$(dirname "$0")" && pwd)"
sdk="${ANDROID_HOME:-$HOME/Library/Android/sdk}"
[[ -x "$sdk/build-tools/35.0.0/aapt2" ]] || sdk="$HOME/Library/Android/sdk"
tools="$sdk/build-tools/35.0.0"
work="$(mktemp -d)"
trap 'rm -r "$work"' EXIT
mkdir -p "$work/res/drawable"
cp "$root/mono.xml" "$work/res/drawable/mono.xml"
echo '<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="local.direct.icon"><uses-sdk android:minSdkVersion="28"/></manifest>' > "$work/AndroidManifest.xml"
"$tools/aapt2" compile --dir "$work/res" -o "$work/icons.zip"
"$tools/aapt2" link -I "$sdk/platforms/android-35/android.jar" --manifest "$work/AndroidManifest.xml" "$work/icons.zip" -o "$work/icons.apk"
unzip -p "$work/icons.apk" res/drawable/mono.xml > "$work/mono.bin"
rsvg-convert "$root/plane.svg" -o "$work/plane.png"
javac -cp "$tools/lib/apksigner.jar" -d "$work" "$root/Sign.java"
python3 "$root/replace.py" "$source_apk" "$work/plane.png" "$work/mono.bin" | java -Xmx1g -cp "$work:$tools/lib/apksigner.jar" Sign "$work/Direct.apk"
"$tools/apksigner" verify --print-certs "$work/Direct.apk"
"$tools/zipalign" -c -P 16 4 "$work/Direct.apk"
python3 "$root/replace.py" "$source_apk" "$work/plane.png" "$work/mono.bin" "$work/Direct.apk"
mv "$work/Direct.apk" "$result"
shasum -a 256 "$result"
