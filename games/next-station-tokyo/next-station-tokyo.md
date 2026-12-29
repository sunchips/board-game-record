# Next Station: Tokyo — Base

- **Players:** 1–4
- **Year published:** 2023
- **Designer:** Matthew Dunstan
- **Publisher:** Blue Orange
- **Rulebook:** <https://blueorangegames.eu/wp-content/uploads/2023/05/NextStationTokyo-Rules-EN.pdf>

The game lasts four rounds, one line per round. A round ends when the fifth subway card turns up. A line can't cross the green loop: it gets into or out of the centre through one of the loop's eight stations.

## End state

| Key                  | Type     | Meaning                                                                                                      |
| -------------------- | -------- | ------------------------------------------------------------------------------------------------------------ |
| `line_score`         | int      | Total of the four lines. A line scores the districts it passes through × its stations in its busiest district. |
| `tourist_stamps`     | int      | Points from tourist stamps, earned with interchanges in the eight outer districts.                           |
| `green_loop_penalty` | int 0–24 | Points lost: 3 for every loop station that none of the player's lines reaches. Recorded as a positive number. |
| `interchange_score`  | int      | Points from interchanges: 5 where three lines meet, 15 for four, 30 for five. The loop counts as a line.     |
| `score`              | int      | Final score. **Authoritative** — highest score wins. Can be negative.                                        |

## Identity

Players have no colours, factions or roles. Leave `identity` unset.

## Scoring

```
score = line_score + tourist_stamps − green_loop_penalty + interchange_score
```

`score` is recorded directly instead of through an `x-score-formula`, because an advanced module can add points that have no key of their own.

Ties go to the player with the best single line; if that is level too, the tied players share the win and are all listed in `winners`. The best line isn't recorded, so mention it in `notes` when it decided the game.

## Advanced modules

Say in `notes` which modules were used. Each shared objective a player meets adds 10 points to `score`. A solo game subtracts 10 points for each module used.
