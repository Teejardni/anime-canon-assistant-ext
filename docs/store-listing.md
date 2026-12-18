# Store listing: Anime Canon Assistant

Text to paste into the Firefox (addons.mozilla.org) and Chrome Web Store forms.

## Name
Anime Canon Assistant

## Short description (Chrome, max 132 characters: 116)
Pick a show, mark your last episode, and see the next canon episode so you can skip filler. No account, no tracking.

## Summary (Firefox, max 250 characters: 221)
Pick an anime, tell it the last episode you watched, and it shows the next canon episode and how many filler episodes to skip. Progress is saved on your device only. No account, no tracking, works with any streaming site.

## Full description
Watching a long-running anime and tired of filler? Anime Canon Assistant tells you what to watch next.

1. Pick a show from the list.
2. Enter the last episode you watched (or tap "I watched it" as you go).
3. See the next canon episode, plus how many episodes to skip to get there.

Features
- Next canon episode and a count of what you can skip
- Progress saved separately for every show, with a progress bar
- Choose what counts as canon
- Works with any streaming site or your own library: nothing to connect, nothing to log in to
- Backup and restore your progress by copy and paste
- Private by design: no account, no analytics, and no network requests. Everything stays on your device.

Unofficial fan tool. Not affiliated with any anime, studio, or streaming service. Show names are used only to
identify which series you are tracking.

Open source (MIT): [https://github.com/Teejardni/anime-canon-assistant-ext]

## Category
Chrome: Entertainment. Firefox: Other (or Photos, Music & Video).

## Tags / keywords
anime, filler, canon, episode tracker, watch order, skip filler

## Single-purpose statement (Chrome)
Track progress through anime series and show the next canon episode.

## Permission justification
- storage: saves the user's episode progress and canon settings locally on their device.
- No host permissions, no content scripts, no remote code.

## Data usage disclosures
- Chrome "Privacy practices": no user data collected; check all three certifications (no selling, no unrelated use, no creditworthiness use).
- Firefox: the manifest declares data_collection_permissions required: ["none"].
- Privacy policy: link to the hosted PRIVACY.md (for example on your repo or GitHub Pages) with your contact email filled in.

## Assets
- Icon: extension/icons/icon-128.png (docs/icon-512.png as a larger copy).
- Screenshots (you take these from the finished build): Chrome wants 1280x800 or 640x400 PNG/JPEG, 1 to 5 images; Firefox accepts any reasonable size.
  Suggested shots: (1) a show selected with the next canon episode and skip note visible, (2) the canon-type toggles, (3) the progress bar mid-show, (4) dark mode.
- Optional Chrome promo tile: 440x280.

## Release checklist
1. Put your own address in `browser_specific_settings.gecko.id` of the manifest.
2. Bump `version` in the manifest for every upload.
3. Run `python scripts/build_data.py`, then `node --test` and `python3 tests/test_parse.py`.
4. Run `scripts/package.sh` and upload the zip from `dist/`.
5. Firefox: create an account at addons.mozilla.org, submit a new add-on (listed), upload the zip. The code is not minified or generated, so no separate source upload is needed.
6. Chrome: register as a developer at the Chrome Web Store dashboard (one-time $5 fee), upload the zip, fill in the listing and privacy tabs.
7. Confirm the animefillerlist.com reply and the credit line before either submission.
