# Canvas — Base

- **Players:** 1–5
- **Year published:** 2021
- **Designers:** Jeffrey Chin and Andrew Nerger
- **Publisher:** Road to Infamy (R2i Games)
- **Rulebook:** <https://www.buffalolib.org/sites/default/files/gaming-unplugged/inst/Canvas%20Instructions.pdf> (the publisher's rulebook, hosted by a library)

Four scoring cards are laid out at the start. On a turn a player either takes an art card, paying inspiration tokens to skip past others, or completes a painting from exactly three art cards and one background. A hand holds at most five art cards.

A painting is scored as soon as it is completed. For every scoring card it satisfies, the player takes ribbons of that card's colour, never more than the card shows. Silver ribbons come from bonus icons: one for each matching element on the painting. The game ends when every player has completed three paintings.

## End state

`N` is the painting, 1 to 3. The rulebook calls the purple ribbon violet.

| Key                                                                          | Type    | Meaning                                                              |
| ---------------------------------------------------------------------------- | ------- | -------------------------------------------------------------------- |
| `score`                                                                      | int     | Final score. **Authoritative** — highest score wins.                 |
| `red_ribbons`, `green_ribbons`, `blue_ribbons`, `purple_ribbons`             | int     | Ribbons collected of each colour.                                    |
| `silver_ribbons`                                                             | int     | Silver ribbons collected.                                            |
| `paintings`                                                                  | int 0–3 | Paintings completed.                                                 |
| `painting_N_scored`                                                          | bool    | Whether the painting scored.                                         |
| `painting_N_red`, `painting_N_green`, `painting_N_blue`, `painting_N_purple` | int     | Ribbons that painting earned.                                        |
| `painting_N_silver`                                                          | int     | Silver ribbons that painting earned.                                 |
| `painting_N_hue`, `painting_N_tone`, `painting_N_texture`, `painting_N_shape` | int    | Visible elements of each kind on that painting.                      |
| `ach_…`                                                                      | bool    | Achievements, listed under `x-achievements` in the schema.           |

The per-painting and `ach_…` keys are optional detail. The rulebook's achievement for passing every scenario spans many sessions, so it is not recorded.

## Identity

Canvas has no factions, colours or roles. Leave `identity` unset.

## Scoring

```
score = points for each ribbon colour + 2 × silver_ribbons
```

The points for a colour depend on how many ribbons of it were collected, read from a table on its scoring card. That isn't a linear sum, so there is no `x-score-formula` and `score` is recorded directly.

Ties go to the player with more inspiration tokens left; if that is level too, the rulebook asks a neutral judge to pick. Say in `notes` what decided it.

For a solo game, put the target you played for in `notes`. The rulebook's solo targets are 25 (easy), 30 (normal), 35 (hard) and 40 (master).
