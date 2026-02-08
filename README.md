# Tic Tac Toe

## Overview

**Tic Tac Toe** is a desktop-based Python game built using Tkinter with a modern dark-mode interface.
It has a classic two-player Tic Tac Toe game focused on clean UI, smooth interactions, and well-structured game logic.

It includes a classic mode and a strategic **Tricky Tiles mode** where players can only keep their latest 3 moves on the board. Older moves disappear automatically, making the game more dynamic and tactical.

The project was built to practice Python GUI development, state management, and creating a polished desktop experience.

## Features

* Main menu to choose game mode
* **Basic Mode** — classic Tic Tac Toe
* **Tricky Tiles Mode** — memory limit of 3 moves per player
* Interactive 3×3 Tic Tac Toe board
* Two-player gameplay (X vs O)
* Dark-mode UI with hover effects
* Clear turn indicators
* Win and draw detection
* Game-over popup alerts
* One-click game reset

## Tech Stack

* **Language**: Python
* **GUI**: Tkinter

## Setup & Run Instructions

### 1. Clone the repository

```bash
git clone https://github.com/AyanMajumdar100/tic-tac-toe.git
cd tic-tac-toe
```

### 2. (Optional) Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**macOS / Linux**

```bash
source venv/bin/activate
```

> No external libraries are required. Tkinter comes bundled with Python.

### 4. Run the game

```bash
python main.py
```

---

## How Tricky Tiles Mode Works

Each player can only keep **3 active tiles** on the board.

When a player places a 4th tile:
✔ their oldest tile disappears
✔ the board updates automatically
✔ wins are calculated only from active tiles

This creates a moving-board strategy experience instead of a static grid.

---

## Application Screenshots

### New Game Mode Selection screen

![Game Begin Screen](https://raw.githubusercontent.com/AyanMajumdar100/tic-tac-toe/main/app-screenshots/new-game-menu-screen.png)

### Game Begin Screen

![Game Begin Screen](https://raw.githubusercontent.com/AyanMajumdar100/tic-tac-toe/main/app-screenshots/game-screen1.png)

### Game Ongoing Screen

![Game Ongoing Screen](https://raw.githubusercontent.com/AyanMajumdar100/tic-tac-toe/main/app-screenshots/game-screen2.png)

### Player Wins Screen

![Player Wins Screen](https://raw.githubusercontent.com/AyanMajumdar100/tic-tac-toe/main/app-screenshots/game-win-screen.png)

## Project Structure

```text
tic_tac_toe/
├── game.py
│
├── app-screenshots/
│   ├── new-game-menu-screen.png
│   ├── game-screen1.png
│   ├── game-screen2.png
│   └── game-win-screen.png
│
├── core/
│   ├── __init__.py
│   ├── state.py
│   ├── errors.py
│
├── tests/
│   ├── __init__.py
│   ├── test_state.py
│
├── ui/
│   ├── __init__.py
│   ├── gui.py
│
├── pyproject.toml
├── .gitignore
└── LICENSE

```

## License

This project uses a **proprietary license**.
Refer to the `LICENSE` file for more details.

---

Built for fun, practice, and clean UI 🎮
Enjoy playing **Tic Tac Toe** ✨
