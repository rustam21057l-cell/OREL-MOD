# Android debug build

The Android debug build runs in GitHub Actions. It downloads the official Telegram Android source, applies the OREL MOD application ID/name/version, and builds the `afatDebug` variant.

## One-time setup

1. Obtain your own Telegram API credentials at https://my.telegram.org.
2. In the OREL-MOD repository, open **Settings → Secrets and variables → Actions**.
3. Add repository secrets:
   - `OREL_API_ID`: your numeric Telegram API ID.
   - `OREL_API_HASH`: your Telegram API hash.
4. Open **Actions → OREL MOD Android debug build → Run workflow**.

Never commit API credentials, signing keys, or passwords to the repository or paste them into chat.

## Output

A successful run uploads `orel-mod-debug-apk` as a workflow artifact. The debug application ID is `org.orel.mod.beta`. This is a development build, not a Play Store release.

The workflow does not unlock Telegram Premium or bypass Telegram server-side restrictions. Telegram's upstream GPL license and branding requirements still apply. Before public distribution, review all upstream notices, publish the corresponding source changes, replace any upstream demo configuration, and complete security testing.
