# Conway's Game of Life: Interactive Digital Ecosystem

Hi! My name is Daniel valencia

An upgraded, highly interactive Python implementation of John Conway's famous cellular automaton, developed as a final project for **Stanford University's Code in Place 2026**.

This project moves away from text-only consoles to provide a beautiful, real-time graphical simulation using **Pygame**.

---

## Enhanced Features

* **Cell Aging Mechanics:** Cells dynamically change color based on their lifespan. Watch your civilization evolve from newborn **Neon Green** sprouts to ancient **Crimson Red** colonies.
* **Live Analytical Dashboard:** Keep track of your ecosystem's metrics in real-time with a built-in top status panel displaying current Generations, Active Cell Population, and the All-Time Peak Record.
* **God Mode Brush Controls:** Take full control of the grid by inserting pre-configured structures instantly using hotkeys, including a special cultural Easter egg: **Karel the Robot**!
* **Continuous Toroidal Grid:** The universe wraps seamlessly around the edges using mathematical modulo calculations, creating an infinite-loop world map.

---

## How to Control the Ecosystem

Launch the application to start in **PAUSED** mode. This allows you to set up your initial digital environment.

### Mouse Actions:
* **Left-Click & Drag:** Spawn individual live cells.
* **Right-Click & Drag:** Erase/Kill cells.
* **Left-Click (with Brush Active):** Stamp a pre-set structure onto the board.

### Keyboard Shortcuts:
* `Spacebar` - Toggle between **RUNNING** and **PAUSED** simulation.
* `R` - Fill the entire grid with a massive, chaotic randomized population.
* `C` - Clear the grid completely (triggers total extinction).
* `0` - Switch back to **Single Cell** default brush.
* `1` - Equip **Glider** brush (a small spaceship traveling diagonally across the map).
* `2` - Equip **Blinker** brush (a simple 3-period oscillating line).
* `K` - Equip **KAREL THE ROBOT** brush (spawns the legendary Code in Place mascot!).

---

## 🛠️ Installation & Execution Guide

### Prerequisites
Make sure you have Python installed on your local computer. This project relies on the external `pygame` library to render the window frame.

### 1. Clone the repository
```bash
git clone https://github.com/Daniel-Valencia-118/-Conway-s-Game-of-Life.git
cd YOUR_REPOSITORY_NAME

### 2. Install Dependencies
Open your terminal or command prompt and execute:

```bash
pip install pygame
```

### 3. Run the Simulation
```bash
python game_of_life.py
```

### Cellular Automaton Rules Applied
Every frame tick updates the entire grid simultaneously applying Conway's original four guidelines based on a cell's 8 immediate neighbors:

* **Underpopulation**: Any live cell with fewer than 2 live neighbors dies.
* **Survival**: Any live cell with 2 or 3 live neighbors lives on to the next generation (and ages!).
* **Overpopulation**: Any live cell with more than 3 live neighbors dies.
* **Reproduction**: Any dead cell with exactly 3 live neighbors transforms into a newborn live cell.

### 🎓 Acknowledgments
Special thanks to the Stanford Code in Place teaching team, community coordinators, and my awesome Section Leader for providing the tools and inspiration to build this program. Happy coding!
