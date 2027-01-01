# 0h h1 solver

A bot that plays [0h h1](https://0hh1.com/), a logic game I have been playing for a while now. It opens the game in Chrome, reads the board, solves it and clicks in the answer. Then it starts the next one.

<img src="docs/bot.gif" width="300" alt="The bot picks a 10 by 10 board, and its empty tiles fill in with yellow and blue, column by column, until the game says Awesome!">

*The bot playing a 10×10 board.*

## The rules of the game

Fill the grid with two colors so that:

- there are never three tiles of the same color in a row, across or down
- every row and column has as many of one color as of the other
- no two rows are the same, and no two columns are the same

## How it works

- **`main.py` solves the board** by backtracking. It goes through the empty tiles one by one, puts in the first color that doesn't break a rule, and moves on. When neither color fits, it goes back and changes an earlier tile.
- **`webscraper.py` plays the game.** It reads the color of every tile from the page, gives the grid to the solver, and then clicks each empty tile: once for yellow, twice for blue.

## Run it

You need Python 3 and Chrome:

```bash
pip install selenium webdriver-manager pynput
python webscraper.py
```

When Chrome opens, click through to the page with the board sizes (close the tutorial if it comes up first), then press `s`. The bot takes over from there.

It plays 6×6 boards. For another size, change the number on the last line of `webscraper.py` to 4, 8 or 10.

To try only the solver, run `python main.py`. It solves an example board and prints it.

## Still to do

After five games the site shows a pop-up asking you to share it, and the bot stops there.
