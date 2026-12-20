# Community data

One file per show in `shows/`, named `<slug>.json` (see `_template.json`). Everything not listed under
`filler` or `mixed` counts as canon.

| field | meaning |
|---|---|
| `slug` | lowercase letters, digits, dashes; must match the file name |
| `title` | display name |
| `episodes` | total episodes covered by this file |
| `filler` | inclusive ranges `[start, end]` of filler episodes |
| `mixed` | optional ranges of episodes that mix canon and filler material |
| `updated` | date last checked, `YYYY-MM-DD` |

Rules: ranges must be in order, must not overlap, and must stay within `episodes`. `python scripts/build_data.py`
validates everything and tells you what to fix.

## Where the facts come from

Contribute only what you know yourself or can establish from primary or official material (for example, which
episodes the publisher's own chapter credits cover). **Do not copy or transcribe another site's list**, even in
part: those lists are other people's work.

## Licence

By contributing a data file you dedicate it to the public domain under
[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The code is MIT-licensed (see `../LICENSE`).

