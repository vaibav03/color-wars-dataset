# Color Wars: the class round robin dataset

This dataset holds all 45 games of the class Color Wars round robin. Ten bots played every other bot once. The bot names are anonymous (Bot 1 to Bot 10).

## The game

```
36 x 34 board ──> two bots, Red and Blue ──> each turn, each bot claims a square
      │                                              │
      └── walls, bombs, crystal zones                └── game ends at the turn limit (most squares wins)
                                                         or when one bot takes the other bot's crystal zone
```

- A bot can claim an empty square or an enemy square that touches its territory (top, bottom, left or right).
- A bomb square also captures the 8 squares around it.
- Each side has a crystal zone of 5 squares. A bot's territory must stay connected to its crystal zone. Squares that are cut off become empty.
- A bot that takes the other side's crystal zone wins at once.

## Two result sets

The class played the games on one shared server. Each bot had 0.5 seconds to choose a move. On class day, the server ran all games at the same time, so the server was slow. When a bot did not answer in time, the server played the bot's first legal move. This is a **server timeout** (a forced move).

| Result set | What it is | Forced moves |
|---|---|---|
| `final` | All 45 games replayed with no server load. These are the official results. | 0 |
| `classday` | The games as they ran in class. | 2,688 |

In 9 games, the winner is different in the two result sets (`games.csv`, column `winner_changed`).

## Files

| File | One row per | Use it for |
|---|---|---|
| `data/games.csv` | game | Results of both sets, side by side. Scores, last turn, lead changes, first contact turn, timeouts per side. |
| `data/standings_final.csv`, `data/standings_classday.csv` | bot | League table: win = 3 points, loss = 0. Ties use head-to-head, then territory difference. |
| `data/squares_per_turn_final.csv`, `data/squares_per_turn_classday.csv` | game and turn | The race: squares each side owns after each turn. |
| `data/timeouts_classday.csv` | forced move | The game, side, bot and turn of each server timeout. |
| `data/final_boards_final.csv`, `data/final_boards_classday.csv` | game and square | The last board of each game. Row 1 is the top row. Column 1 is the left column. |
| `data/map.json` | - | Board size, walls, bombs and crystal zones (square index = (row-1) x 36 + (col-1)). |
| `data/boards_final/<game_id>.json`, `data/boards_classday/<game_id>.json` | game | Every board of every turn, in a compact form. Use `tools/decode.py` or `tools/decode.js` to rebuild them. |

### Column notes

- `turn 0` is the start board. `last_turn` is the number of the last turn.
- `state` in the board files is `empty`, `red`, `blue`, `wall` or `bomb`.
- `crystal_zone` is `red` or `blue` for the 10 crystal squares, and empty for all other squares.
- `final_reason` and `classday_reason` are `territory` (most squares at the end) or `crystal` (crystal zone taken).

### The compact board form

Each board file has `start` (the turn 0 board, 1224 characters, row by row) and `changes`. The text `changes.split(",")[t-1]` lists the squares that changed from turn t-1 to turn t. Each change is 3 characters: a 2-character base-36 square index, then the new character (`.` empty, `R` red, `B` blue, `#` wall, `*` bomb).

```
python tools/decode.py data/boards_final/r01-s01.json 500     # print the board at turn 500
```

## Start with d3

```html
<script src="https://cdn.jsdelivr.net/npm/d3@7"></script>
<script>
d3.csv("data/games.csv", d3.autoType).then(games => {
  console.log(games.length, games[0]);   // 45 games, both result sets per row
});
</script>
```

- Serve the folder with a local web server (`python3 -m http.server 8000`), then open `http://localhost:8000/`. A `file://` page cannot load the data.
- To compare the result sets, match the `final` and `classday` files on `game_id` (and `turn`).
- For a board map, draw one `rect` per row of `final_boards_*.csv`: x from `col`, y from `row` (row 1 at the top), fill from `state`.
- To animate a game, load `data/boards_final/<game_id>.json` and rebuild each turn with `tools/decode.js`.
