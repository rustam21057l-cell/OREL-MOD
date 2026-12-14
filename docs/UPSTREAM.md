# Android upstream integration

ОРЁЛ MOD is intended to be based on the official Telegram Android client source:

- Repository: https://github.com/TelegramMessenger/Telegram-Android
- License: GNU GPL v2 (see `LICENSE-TELEGRAM-GPL-2.0.txt`).
- Upstream build requirements currently documented by Telegram: Android Studio 2025.1.4, Android SDK 36, NDK 27.2.12479018.

## Get the source

From the repository root:

```bash
bash scripts/fetch-upstream.sh
```

The source is placed in the ignored `upstream/` directory. It is deliberately not copied into this repository by the bootstrap script because it is a large project with Git submodules and should retain its upstream Git history.

## Before producing an OREL MOD build

1. Keep the app clearly identified as an unofficial third-party client. Do not use Telegram's official app name or standard logo as OREL MOD branding.
2. Configure a distinct application ID (`org.orel.mod`) and OREL MOD version metadata.
3. Obtain and configure an API ID/hash for this app using Telegram's documented developer process. Never commit credentials.
4. Configure a Firebase project for the OREL MOD application ID if push notifications are required. Keep its configuration out of public commits.
5. Configure a private release signing key through protected CI secrets. Never upload the keystore or passwords to the repository.
6. Apply OREL MOD changes as a small, reviewable patch set on top of a pinned upstream commit.
7. Build and test a debug APK before attempting a signed release.

## Current status

The repository currently contains project metadata, documentation, license notice, and repository checks. The Android source has **not** yet been imported, OREL MOD patches have **not** been applied, and no APK has been built. A successful repository check is not an Android build.
