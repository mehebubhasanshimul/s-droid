# S-Droid অ্যাপ APK workflow paste

GitHub repo `s-droid`-এ এই ফাইলটা বানাও:

```text
.github/workflows/build-s-droid-app.yml
```

ভিতরে নিচের পুরো লেখাটা paste করো:

```yaml
name: Build S-Droid App

on:
  workflow_dispatch:
  push:
    paths:
      - "android/**"
      - "site/index.html"

permissions:
  contents: write

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: "17"
      - name: Use his S-Droid icon as launcher icon
        run: |
          mkdir -p android/app/src/main/res/mipmap-xxxhdpi
          base64 -d site/assets/icon.png.b64 > android/app/src/main/res/mipmap-xxxhdpi/ic_launcher.png
          cp android/app/src/main/res/mipmap-xxxhdpi/ic_launcher.png android/app/src/main/res/mipmap-xxxhdpi/ic_launcher_round.png
          rm -rf android/app/src/main/res/mipmap-anydpi-v26
      - name: Build APK
        working-directory: android
        run: |
          gradle wrapper --gradle-version 8.7
          ./gradlew assembleDebug --stacktrace
      - name: Publish Release
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          VERSION=$(python3 -c "import json;print(json.load(open('android/version.json'))['version'])")
          cp android/app/build/outputs/apk/debug/app-debug.apk app-debug.apk
          gh release create "app-v$VERSION" app-debug.apk --title "S-Droid App v$VERSION" --notes "S-Droid App Store v$VERSION — CYBER TEAM HELP" || gh release upload "app-v$VERSION" app-debug.apk --clobber
          gh release edit "app-v$VERSION" --latest
```

তারপর **Actions → Build S-Droid App → Run workflow** চালাও। শেষ হলে APK:

```text
https://github.com/mehebubhasanshimul/s-droid/releases/latest/download/app-debug.apk
```
