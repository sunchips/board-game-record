<p align="center"><img src="icon.png" width="160" alt="Board Game"></p>

# board-game-record

Schema and rules catalog for recording board game end-states. This repo defines the **contract**: the JSON Schema each record conforms to, per-game and variant schemas, how the apps present each game, and the rules summaries. Session records themselves live in the database of [`board-game-server`](https://github.com/sunchips/board-game-server), not here.

A record captures the end-state of a session (final resources, VP/coins, assets, eliminations, winners) as JSON. Free-form fields (names, notes, identity) accept any Unicode; see [`docs/NAMING.md`](docs/NAMING.md) for the encoding policy.

Two sibling repos use this one:

- `board-game-server` copies the schemas into its build, validates every record against them and serves the game list from them at `GET /api/games`.
- `board-game-app-ios` builds its forms from that list, and carries a copy of the current games for offline use.

## Layout

```
schema/core.schema.json         # cross-game record fields
schema/extensions.schema.json   # the optional x- keys of a game schema
docs/SCHEMA.md                  # field-by-field spec, x- keys included
docs/NAMING.md                  # game/variant naming conventions
tools/validate.py               # validates records
tools/check_schemas.py          # validates the schemas and game folders
games/<game>/                   # one folder per game; <game>.<year> if titles clash
  README.md                     # overview, list of variants
  <game>.schema.json            # base ruleset
  <game>.md                     # rules summary + rulebook link
  example.json                  # example record, used as a test fixture
  <variant>.schema.json         # expansion or option (zero or more)
```

## Games

| Game | Folder | Notes |
| ---- | ------ | ----- |
| Bunny Kingdom | [`bunny-kingdom`](games/bunny-kingdom/) |  |
| Calico | [`calico`](games/calico/) | derived total |
| Canvas | [`canvas`](games/canvas/) | 12 scoring cards as variants, achievements |
| Catan | [`catan`](games/catan/) | derived total |
| Codenames | [`codenames`](games/codenames/) | teams |
| Coup | [`coup.2012`](games/coup.2012/) | elimination |
| Everdell | [`everdell`](games/everdell/) |  |
| Hanabi | [`hanabi`](games/hanabi/) | cooperative |
| Hibachi | [`hibachi`](games/hibachi/) |  |
| Hues and Cues | [`hues-and-cues`](games/hues-and-cues/) |  |
| Jaipur | [`jaipur`](games/jaipur/) |  |
| King of New York | [`king-of-new-york`](games/king-of-new-york/) | elimination |
| Next Station: Tokyo | [`next-station-tokyo`](games/next-station-tokyo/) |  |
| Parks | [`parks`](games/parks/) |  |
| Petiquette | [`petiquette`](games/petiquette/) |  |
| Scythe | [`scythe`](games/scythe/) |  |
| Secret Hitler | [`secret-hitler`](games/secret-hitler/) | teams |
| The King Is Dead | [`the-king-is-dead`](games/the-king-is-dead/) |  |
| Viticulture | [`viticulture`](games/viticulture/) |  |
| Wavelength | [`wavelength`](games/wavelength/) | teams |

## Adding a game

1. Create `games/<slug>/` with the files above. [`docs/NAMING.md`](docs/NAMING.md) covers the slug, [`docs/SCHEMA.md`](docs/SCHEMA.md) the schema.
2. Set the [presentation keys](docs/SCHEMA.md#presentation-keys--what-the-apps-need-to-show-a-game) the game needs: publication year, teams, elimination, cooperative play, labels, achievements. Leave out whatever the defaults get right.
3. If the total is a plain sum of components, declare `x-score-formula`; otherwise record a score key.
4. Run the checks below and push to `main`.

That is all. The production server redeploys itself with the new schemas once the checks pass, and the app picks the game up from the server, with a neutral picture. Adding artwork and an offline copy to the app is optional and described in its README.

Changing a game that already has records: stored records are not validated again until somebody edits one, and an edit must satisfy the schema of that day. Adding keys is safe. Removing or renaming a key, or narrowing a range, can make an old record impossible to save again.

## Checks

```bash
pip install -r tools/requirements.txt
python tools/check_schemas.py                     # schemas, x- keys, game folders
python tools/validate.py games/*/example.json     # or any record files
```

`validate.py` prints `PASS` or `FAIL` per file, with a JSON Pointer to each offending field. Both exit with 0 only if everything passes. The **Tests** workflow runs the same two commands on every pull request and push to `main`, and the production server refuses to deploy a commit of this repo whose run did not succeed.

The server and app workflows check out the branch of this repo with the same name as theirs, or `main` if there is none, so matching branch names test a change across all three.

## Scores

A game's total is either derived or recorded. `x-score-formula` maps `end_state` keys to integer multipliers, and the total is the sum of value × multiplier, a `true` flag counting as 1. Games that can't be scored that way record a `score`, `vp` or `coins` key instead, and some have no score at all. See [`docs/SCHEMA.md`](docs/SCHEMA.md#x-score-formula--deriving-vp-from-components).
