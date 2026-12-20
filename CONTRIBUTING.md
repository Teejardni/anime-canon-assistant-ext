# Contributing

Thanks for helping out. This is a small project with a few firm rules that keep it simple and private.

## Ground rules

- **No network requests and no new permissions** in the extension without discussing it in an issue first.
  The privacy policy promises both, so changing them means changing the policy and the store disclosures.
- **No tracking, analytics, or third-party code.**
- **Don't copy episode lists from other sites into the repo**, even partly. Data files must come from your own
  knowledge or primary/official material, and each file must say how in its `basis` field.
- Keep the core logic in `extension/core.js` free of browser APIs so it stays testable.
- Use `textContent`, not `innerHTML`, for anything that comes from data or user input.

## Setting up

See the README. Run `node --test` and `python3 -m unittest discover -s tests` before opening a pull request.

## Good first contributions

- **Add or fix a show:** copy `data-src/_template.json` to `data-src/shows/<slug>.json`, fill it in
  (see `data-src/README.md`), and run `python scripts/build_data.py`; it tells you what's wrong. Contributions
  are dedicated to the public domain under CC0.
- **Bug reports:** include your browser and version, what you clicked, and what you expected.
  If the popup shows a data error, say which show.
- **UI and accessibility fixes:** keyboard use, contrast in light and dark mode, screen readers.
- **Tests:** especially for edge cases in `core.js`.

## Pull requests

1. Keep each PR focused on one change.
2. Add or update tests for logic changes.
3. Describe what you changed and how you tested it in a browser (Firefox, Chrome, or both).
4. By contributing you agree your work is released under the project's MIT licence.
