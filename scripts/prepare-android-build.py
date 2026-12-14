#!/usr/bin/env python3
"""Prepare the upstream Telegram Android checkout for an OREL MOD debug build."""
import os
import re
from pathlib import Path

root = Path(os.environ.get("ANDROID_SOURCE_DIR", "upstream"))
api_id = os.environ.get("OREL_API_ID", "").strip()
api_hash = os.environ.get("OREL_API_HASH", "").strip()

if not api_id.isdigit() or not api_hash:
    raise SystemExit(
        "Missing OREL_API_ID or OREL_API_HASH. Add both as GitHub Actions secrets; "
        "obtain your own credentials from https://my.telegram.org."
    )
if len(api_hash) != 32:
    raise SystemExit("OREL_API_HASH must be the 32-character API hash issued by Telegram.")

gradle = root / "gradle.properties"
build_vars = root / "TMessagesProj/src/main/java/org/telegram/messenger/BuildVars.java"
strings = root / "TMessagesProj/src/main/res/values/strings.xml"

text = gradle.read_text(encoding="utf-8")
text = re.sub(r"(?m)^APP_PACKAGE=.*$", "APP_PACKAGE=org.orel.mod", text)
text = re.sub(r"(?m)^APP_VERSION_CODE=.*$", "APP_VERSION_CODE=1", text)
text = re.sub(r"(?m)^APP_VERSION_NAME=.*$", "APP_VERSION_NAME=0.1.0-dev", text)
gradle.write_text(text, encoding="utf-8")

text = build_vars.read_text(encoding="utf-8")
text, n_id = re.subn(r"public static int APP_ID = \d+;", f"public static int APP_ID = {api_id};", text)
text, n_hash = re.subn(r'public static String APP_HASH = "[^"]*";', f'public static String APP_HASH = "{api_hash}";', text)
if n_id != 1 or n_hash != 1:
    raise SystemExit("Could not safely patch the upstream API configuration.")
text = text.replace('public static boolean SUPPORTS_PASSKEYS = true;', 'public static boolean SUPPORTS_PASSKEYS = false;')
text = text.replace('public static boolean SUPPORTS_FPNV = true;', 'public static boolean SUPPORTS_FPNV = false;')
build_vars.write_text(text, encoding="utf-8")

text = strings.read_text(encoding="utf-8")
text = re.sub(r'(<string name="AppName">).*?(</string>)', r'\1ОРЁЛ MOD\2', text, count=1)
text = re.sub(r'(<string name="AppNameBeta">).*?(</string>)', r'\1ОРЁЛ MOD Dev\2', text, count=1)
strings.write_text(text, encoding="utf-8")

print("Prepared OREL MOD debug configuration (org.orel.mod.beta).")
