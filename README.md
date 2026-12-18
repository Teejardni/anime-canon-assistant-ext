# Anime Canon Assistant

A small Firefox and Chrome extension for long-running anime. Pick a show, tell it the last episode you
watched, and it shows the **next canon episode** and how many filler episodes you can skip to get there.

- Progress is saved per show, with a progress bar
- Choose whether mixed canon/filler episodes count as canon
- Works with any streaming site or local library: nothing to connect or log in to
- Private by design: no account, no analytics, no network requests. See [PRIVACY.md](PRIVACY.md)
- Backup and restore your progress by copy and paste

Unofficial fan tool, not affiliated with any anime, studio, or streaming service.

## Run it from source

You need Python 3.10+ and Node 18+. No packages to install.

```bash
python scripts/build_data.py                          # builds extension/data/ from data-src/shows
python scripts/build_data.py --src data-src/examples  # or try it with the fictional example show
```

- **Firefox:** open `about:debugging#/runtime/this-firefox`, choose **Load Temporary Add-on**, select `extension/manifest.json`.
- **Chrome:** open `chrome://extensions`, enable Developer mode, **Load unpacked**, select `extension/`.

## Tests

```bash
node --test                              # core logic
python3 -m unittest discover -s tests    # data validation and build
```

## Package for the stores

```bash
./scripts/package.sh    # dist/anime-canon-assistant-<version>-firefox.zip and -chrome.zip
```

Store text and a release checklist are in [docs/store-listing.md](docs/store-listing.md).

## Data

Canon/filler classifications live in [`data-src/shows/`](data-src/README.md), one small JSON file per show,
written by contributors from their own knowledge and public domain (CC0). Adding or fixing a show is a
five-minute pull request. The extension shows episode numbers only.

## How it's built

- `extension/core.js`: pure logic (next canon, skip count, progress, backup validation), unit-tested
- `extension/popup.*`: the UI; reads bundled JSON from `extension/data/`
- `scripts/build_data.py`: validates `data-src/` and builds that JSON

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Code is [MIT](LICENSE); data is CC0.
