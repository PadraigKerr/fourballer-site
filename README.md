# fourballer.com

Static site for the Fourballer app's **privacy policy**, **terms of service**
and **support** page. Plain HTML and one stylesheet — no build step, no
dependencies, no external requests (not even a web font: a privacy policy has
to render in exactly the kind of locked-down browser where a font host is
blocked).

Served by GitHub Pages from `main`. A push deploys.

## Why this repo is separate, and public

The app lives in `PadraigKerr/FourBaller`, which is **private**. GitHub Pages
from a private repository needs a paid GitHub plan, so the site is a separate
public repo. Nothing here is secret — these pages are published by definition.

**The app's draft legal documents are deliberately NOT copied here.**
`docs/legal/*-DRAFT.md` in the app repo are marked "NOT REVIEWED BY A LAWYER,
DO NOT PUBLISH AS-IS". The finished copy replaces the placeholders below.

## Layout

```
index.html        landing page
privacy/          /privacy  — App Store Connect "Privacy Policy URL" (required)
terms/            /terms
support/          /support  — App Store Connect "Support URL" (required)
confirmed/        /confirmed — the confirm link's state page (FourBaller#3525)
style.css         design tokens copied from the app's theme.js
404.html          every missing path; hands /v/<code> and /vs/<code> on
                  (the short confirm link, FourBaller#2324)
CNAME             fourballer.com
.nojekyll         serve files as-is, no Jekyll processing (it is also what
                  lets Pages serve the dot-directory .well-known/)
.well-known/apple-app-site-association
                  Universal Links (FourBaller#2910)
```

### The short confirm link: `/v/<code>` (FourBaller#2324)

The "confirm your email" link is `https://fourballer.com/v/<code>`, where
`<code>` is 22 letters and digits. Pages has no server-side redirects, so
`/v/<code>` is not a file: Pages serves `404.html` (status 404), whose script
sends a well-formed code on with `location.replace` to the confirm function,
`email-verify-link?c=<code>`, on production. `/vs/<code>` does the same for
staging. Anything else is an ordinary "not found" page. The site holds no
secret: both function URLs are public, and the code is checked, single use,
by the function. With the app installed, `/v/` opens the app instead (see
below), which hands the code to the same function.

### Universal Links: `.well-known/apple-app-site-association` (FourBaller#2910)

With the production app (`X7GCC6PFKC.com.fourballer.app`, built with
`applinks:fourballer.com`) installed, iOS opens these links in the app and in
no other app: `/reset` and `/reset/` (the password-reset link, so a rogue
app that claims `fourballer://` can no longer be handed it), `/join` and
`/join/` (invitations) and `/v/<code>` with a 22-character code (the short
confirm link). Exactly the paths the app reads: anything else under them,
such as a malformed `/v/` link, stays on this site. A reset link
whose `#fragment` names the dev build (`to=fourballer-dev://…`, staging) is
excluded and stays on the page. Without the app, or on a desktop, the pages
work as before. The app reads each link as the page would hand it on
(FourBaller `app/src/data/universallink.js`), and FourBaller keeps a copy of
this file at `site/.well-known/apple-app-site-association` that its tests
check against the app's config: change both together.

Pages serves the file, which has no extension, as
`application/octet-stream` and cannot set headers; Apple's CDN has taken
that from other Pages sites, and the second check below confirms it for this
one. No redirect may sit in front of the file. Check after a
deploy: `curl -sI https://fourballer.com/.well-known/apple-app-site-association`
(200, no redirect) and
`curl -s https://app-site-association.cdn-apple.com/a/v1/fourballer.com`
(Apple's cached copy, refreshed within about a day).

Android App Links need `.well-known/assetlinks.json` with the Play app-signing
certificate's SHA-256. It is not here yet: that fingerprint is Patrick's to
copy from Play Console (FourBaller#2910).

### The confirm link's state page: `/confirmed/` (FourBaller#3525)

A Supabase function can't serve a page without a custom domain (a GET's
`text/html` is rewritten to `text/plain`), so `email-verify-link` 302s here
once its `CONFIRM_PAGE_URL` is set, with
`?s=confirmed|expired|used|failed|mismatch&app=fourballer|fourballer-dev[&e=expired|invalid]`.
The page shows that state's words (Bruce, D-1147; failed and mismatch,
Bruce 30 Dec 2026, FourBaller#2266), tries
`<app>://email-confirmed[?error=<e>]` once (`?error=failed` or
`?error=mismatch` for those two), and keeps the [Open Fourballer]
button; for Confirmed and Already confirmed it shows the "No app on this
device" lines after about 1.5 s. Any other query shows the Expired words
and links `fourballer://email-confirmed?error=invalid`. The script
(`confirmed/confirmed.js`) writes nothing from the query into the page.

Directories rather than `privacy.html` so the URLs are clean
(`fourballer.com/privacy`) without server-side rewriting.

## Before this goes live

1. ~~**`/privacy` and `/terms` are placeholders.**~~ **Done, 3 Oct.** Bruce's
   finished documents are published, effective 3 October 2026. His prose is
   verbatim — verified word-for-word against his files. The only markup change
   was converting literal `- ` bullets, which his markdown-to-HTML converter had
   left as text inside `<p>`, into real `<ul>` lists; no words were altered.
   The amber banner on `/support` is gone with them.
2. ~~**`/support` has no contact address.**~~ **Done.** `/support` now links
   `support@fourballer.com` (Microsoft 365, confirmed working). App Store
   Connect requires a Support URL and a reviewer will follow it, so this had
   to be a real monitored mailbox rather than an invented one.
3. ~~**Every page carries `noindex`.**~~ **Done, 3 Oct** — removed from all
   four pages now that the real documents are published.

**DNS is now the only thing left.** The three content blockers above are
cleared, so the site is ready for the apex records to move — Patrick's hands,
at GoDaddy. Enforce HTTPS can be switched on once the certificate provisions.

## DNS

The domain's nameservers stay at GoDaddy. Only the website records change —
the apex `A` records and `www`. **`MX`, `SPF` and the Microsoft 365
verification `TXT` must be left alone**: the domain runs M365 email, and
moving nameservers or clearing records would break it.

## Local preview

```sh
python3 -m http.server 8000
# then open http://localhost:8000
```
