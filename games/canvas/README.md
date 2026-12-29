# Canvas

- **Slug:** `canvas`
- **Year published:** 2021
- **Designers:** Jeffrey Chin and Andrew Nerger

Players are painters who layer transparent art cards over a background. The icons that stay visible decide which of the four scoring cards in play a painting satisfies, and each satisfied card pays out ribbons. Everyone makes three paintings; the most points wins.

## Files

- [`canvas.schema.json`](canvas.schema.json) / [`canvas.md`](canvas.md) — base game.
- `<scoring card>.schema.json` — one per scoring card, see below.
- [`example.json`](example.json) — example session record.

## Variants

The twelve scoring cards are recorded as `variants`, and a record lists the four that were in play: `composition`, `consistency`, `emphasis`, `hierarchy`, `movement`, `proportion`, `proximity`, `repetition`, `space`, `style`, `symmetry`, `variety`. They add no `end_state` keys, so their schemas are empty and share the rules summary in [`canvas.md`](canvas.md).

Expansions (_Reflections_, _Finishing Touches_) get their own delta schemas the first time they're played.
