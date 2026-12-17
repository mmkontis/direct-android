# Direct launcher icon

[plane.svg](plane.svg) draws the folded paper plane. [mono.xml](mono.xml) supplies the monochrome layer for themed icons. The Android release keeps the original adaptive icon insets and light background.

The packaging script accepts the original project builds of Direct 7, 8 and 8.1. It checks each input by SHA-256, compiles the new layers and signs with the existing local project key. The release archives exclude that private key. The script compares the contents of every entry and stops unless only the two icon resources changed. It also checks the signature and 16 KB native library alignment.

Tools used for packaging include JDK 17, Android SDK Platform 35, Build Tools 35.0.0, Python 3 and librsvg.
