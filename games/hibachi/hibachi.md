# Hibachi — Base

- **Players:** 2–4
- **Year published:** 2021
- **Designer:** Marco Teubner
- **Publisher:** Grail Games
- **Rulebook:** <https://www.rulespal.com/rulebooks/hibachi.pdf> (the publisher's rulebook, hosted by RulesPal)

Each chef has six chips in their colour, worth 100 to 600. A round has four steps: throw chips onto the cooking area, resolve the action spaces, trade ingredients, then cook. A recipe is cooked by discarding the three ingredients it lists; once per recipe, two chili cards can stand in for a missing ingredient.

Chefs cook one at a time, clockwise from the head chef. The game ends the moment somebody cooks their third recipe.

## End state

| Key                 | Type    | Meaning                                                  |
| ------------------- | ------- | -------------------------------------------------------- |
| `recipes_completed` | int 0–3 | Recipes the player had cooked when the game ended.       |

## Identity

The player's chip colour: `black`, `blue`, `green` or `red`.

## Scoring

There is no score, so no `x-score-formula`. The player with `recipes_completed == 3` is the only entry in `winners`: because chefs cook in turn and the game stops at once, two players can't finish together.
