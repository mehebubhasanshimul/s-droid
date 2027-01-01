# Workflow paste

GitHub repo `s-droid`-এ এই ফাইলটা বানাও:

```text
.github/workflows/update-s-droid.yml
```

ভিতরে নিচের পুরো লেখাটা paste করো:

```yaml
name: Update S-Droid repo

on:
  workflow_dispatch:
  schedule:
    - cron: "17 3 * * *"

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: s-droid-pages
  cancel-in-progress: false

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: "17"
      - name: Install fdroidserver
        run: |
          sudo apt-get update -qq && sudo apt-get install -y -qq apksigner
          pip install fdroidserver "qrcode[pil]"
      - name: Download latest APKs from GitHub Releases
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: python3 scripts/update_repo.py --all
      - name: Restore signing keystore from secret
        env:
          FDROID_KEYSTORE_BASE64: ${{ secrets.FDROID_KEYSTORE_BASE64 }}
        run: |
          if [ -n "$FDROID_KEYSTORE_BASE64" ]; then
            echo "$FDROID_KEYSTORE_BASE64" | base64 -d > fdroid/keystore.p12
            echo "SIGNED=1" >> "$GITHUB_ENV"
          else
            echo "SIGNED=0" >> "$GITHUB_ENV"
            echo "::warning::FDROID_KEYSTORE_BASE64 secret নেই — unsigned index বানানো হচ্ছে। docs/SIGNING-KEY-BN.md দেখো।"
          fi
      - name: Build F-Droid index (S-Droid)
        working-directory: fdroid
        env:
          FDROID_KEYSTORE_PASS: ${{ secrets.FDROID_KEYSTORE_PASS }}
          FDROID_KEY_PASS: ${{ secrets.FDROID_KEY_PASS }}
          FDROID_KEY_ALIAS: ${{ secrets.FDROID_KEY_ALIAS }}
        run: |
          mkdir -p repo/icons
          base64 -d ../site/assets/icon.png.b64 > repo/icons/icon.png
          if [ "$SIGNED" = "1" ]; then
            cat >> config.yml <<EOF
          keystore: keystore.p12
          repo_keyalias: ${FDROID_KEY_ALIAS:-s-droid}
          keystorepass: $FDROID_KEYSTORE_PASS
          keypass: $FDROID_KEY_PASS
          EOF
            fdroid update -c --rename-apks --pretty
            fdroid update --rename-apks --pretty
          else
            fdroid update -c --rename-apks --pretty --nosign
          fi
          rm -f keystore.p12
      - name: Assemble site
        run: |
          mkdir -p _site/fdroid
          cp -r site/* _site/
          for f in icon.png icon.webp background.webp background.jpg favicon.png favicon.ico; do base64 -d "site/assets/$f.b64" > "_site/$f"; done
          python3 -c "import qrcode; qrcode.make('https://mehebubhasanshimul.github.io/s-droid/fdroid/repo').save('_site/qr.png')"
          cp -r fdroid/repo _site/fdroid/repo
          cp inventory-report.json _site/ || true
      - uses: actions/upload-pages-artifact@v3
        with:
          path: _site
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```
