"""
Build browser.json for ytmusicapi from the YTMUSIC_COOKIE secret.

Only the cookie is needed: ytmusicapi recomputes the SAPISIDHASH
authorization header from the cookie on every request, so the
Authorization value written here is just a marker that tells it to
use browser authentication.
"""
import json
import os
import sys

cookie = os.environ.get("YTMUSIC_COOKIE", "").strip()

if not cookie:
    print("YTMUSIC_COOKIE secret is not set; skipping browser.json generation.")
    sys.exit(0)

# Accept a pasted "Cookie: ..." / "cookie: ..." line as well as the bare value.
if cookie.lower().startswith("cookie:"):
    cookie = cookie.split(":", 1)[1].strip()
# Collapse any line breaks introduced when copying.
cookie = " ".join(cookie.split())
# Strip surrounding quotes if the value was copied from a JSON/fetch snippet.
if len(cookie) >= 2 and cookie[0] == cookie[-1] and cookie[0] in "'\"":
    cookie = cookie[1:-1]

if "__Secure-3PAPISID=" not in cookie:
    print(
        "::error::YTMUSIC_COOKIE does not contain __Secure-3PAPISID. "
        "Copy the whole Cookie header from a request to music.youtube.com while signed in."
    )
    sys.exit(1)

headers = {
    "Accept": "*/*",
    "Authorization": "SAPISIDHASH 0_placeholder",
    "Content-Type": "application/json",
    "X-Goog-AuthUser": os.environ.get("YTMUSIC_AUTHUSER", "0").strip() or "0",
    "x-origin": "https://music.youtube.com",
    "Cookie": cookie,
}

with open("browser.json", "w", encoding="utf-8") as f:
    json.dump(headers, f)

print("browser.json created from YTMUSIC_COOKIE.")
