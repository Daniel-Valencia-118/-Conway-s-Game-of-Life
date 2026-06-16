import pygame
import copy
import random

# --- 1. INITIAL CONFIGURATION ---
pygame.init()

WIDTH, HEIGHT = 1400, 700
TILE_SIZE = 15  # Smaller tile size makes the Karel sprite look detailed and crisp
COLS = WIDTH // TILE_SIZE
ROWS = HEIGHT // TILE_SIZE

# Color Palette (RGB)
BLACK = (10, 10, 10)       # Dead cell background
GRAY = (40, 40, 40)        # Grid line color
WHITE = (255, 255, 255)    # UI Text color
YELLOW = (255, 255, 0)     # Stats dashboard text color
CYAN = (0, 255, 255)       # Selected brush mode color

# Cell Aging Color Palette (Mapped from age level 1 to 5)
COLOR_PALETTE = {
    1: (0, 255, 100),   # Neon Green (Newly born cell)
    2: (0, 200, 255),   # Light Cyan (Young cell)
    3: (0, 100, 255),   # Deep Blue (Adult cell)
    4: (200, 0, 255),   # Vibrant Purple (Senior cell)
    5: (255, 50, 50)    # Crimson Red (Stable / Ancient colony)
}

# Window Management
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Conway's Game of Life - Code in Place Edition")
clock = pygame.time.Clock()
font_ui = pygame.font.SysFont("Arial", 14, bold=True)

# --- 2. PRE-SET GOD MODE PATTERNS ---
PATTERNS = {
    "glider": [
        [0, 1, 0], 
        [0, 0, 1], 
        [1, 1, 1]
    ],
    "blinker": [
        [1, 1, 1]
    ],
    # Custom binary matrix mapping the visual shape of Karel the Robot
    "karel": [
        [0, 0, 1, 1, 1, 1, 1, 0, 0],
        [0, 0, 1, 0, 0, 0, 0, 1, 0],
        [0, 0, 1, 0, 1, 1, 0, 0, 1],
        [0, 0, 1, 0, 1, 0, 1, 0, 1],
        [0, 0, 1, 0, 1, 0, 1, 0, 1],
        [0, 0, 1, 0, 1, 0, 1, 0, 1],
        [0, 0, 1, 0, 1, 1, 1, 0, 1],
        [1, 1, 1, 0, 0, 0, 0, 0, 1],  # Left mechanical arm
        [1, 0, 1, 0, 0, 1, 1, 0, 1],  # Horizontal interface slot
        [1, 0, 0, 1, 0, 0, 0, 0, 1],  # Bottom diagonal chassis cut
        [0, 0, 0, 0, 1, 1, 1, 1, 0],  # Bottom base plate
        [0, 0, 0, 0, 1, 0, 0, 0, 0],  # Lower leg structure
        [0, 0, 0, 0, 1, 1, 1, 0, 0]   # Right foot
    ]
}

# --- 3. CORE SIMULATION LOGIC ---

def create_grid(randomize=False):
    """Initializes a 2D array grid. Populates randomly or fills with zeros."""
    if randomize:
        return [[random.choice([0, 1]) for _ in range(COLS)] for _ in range(ROWS)]
    return [[0 for _ in range(COLS)] for _ in range(ROWS)]

def draw_grid(screen, grid):
    """Renders the cell matrix states and applies the color-by-age map."""
    screen.fill(BLACK)
    for row in range(ROWS):
        for col in range(COLS):
            age = grid[row][col]
            if age > 0:
                # Fetch age color, default to level 5 if it somehow overflows
                color = COLOR_PALETTE.get(age, COLOR_PALETTE[5])
                pygame.draw.rect(screen, color, (col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE))
            # Draw subtle grid lines for accurate mouse tracking
            pygame.draw.rect(screen, GRAY, (col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE), 1)

def update_grid(grid):
    """Calculates the next generation state using Conway's original Cellular Automaton rules."""
    new_grid = copy.deepcopy(grid)
    for row in range(ROWS):
        for col in range(COLS):
            live_neighbors = 0
            
            # Check the surrounding 3x3 neighborhood zone
            for i in range(-1, 2):
                for j in range(-1, 2):
                    if i == 0 and j == 0: 
                        continue # Skip the current target cell itself
                    
                    # Apply Modulo (%) wrapping logic to handle grid boundary loops (Toroidal system)
                    r = (row + i) % ROWS
                    c = (col + j) % COLS
                    if grid[r][c] > 0: 
                        live_neighbors += 1
            
            # Rule 1 & 3: Underpopulation or Overpopulation causes death
            if grid[row][col] > 0 and (live_neighbors < 2 or live_neighbors > 3):
                new_grid[row][col] = 0
            # Rule 2: Survival causes cell to grow older and change color
            elif grid[row][col] > 0 and (2 <= live_neighbors <= 3):
                new_grid[row][col] = min(grid[row][col] + 1, 5) # Caps age level at 5
            # Rule 4: Reproduction prompts birth out of empty dead space
            elif grid[row][col] == 0 and live_neighbors == 3:
                new_grid[row][col] = 1
    return new_grid

def paste_pattern(grid, start_row, start_col, pattern_name):
    """Pastes a structured pre-set 2D matrix model directly onto the cursor grid coordinates."""
    pattern = PATTERNS[pattern_name]
    for r, row in enumerate(pattern):
        for c, val in enumerate(row):
            grid_r = (start_row + r) % ROWS
            grid_c = (start_col + c) % COLS
            if val == 1:
                grid[grid_r][grid_c] = 1 # Spawns cell with age level 1

def get_population(grid):
    """Counts current absolute quantity of live cells across the ecosystem."""
    return sum(1 for row in grid for cell in row if cell > 0)

def draw_dashboard(screen, playing, generation, pop, peak, brush_mode):
    """Renders the graphical stats monitor and live instructions overlay at the top."""
    # Semi-transparent top bar layout container
    pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, 80))
    pygame.draw.line(screen, GRAY, (0, 80), (WIDTH, 80), 2)
    
    status_label = "RUNNING" if playing else "PAUSED"
    controls_txt = font_ui.render(f"[{status_label}] Spacebar: Play/Pause   |   C: Clear Grid   |   R: Random Population    |   ESC: Exit", True, WHITE)
    screen.blit(controls_txt, (10, 10))
    
    stats_txt = font_ui.render(f"Generation: {generation}       |       Current Cells: {pop}      |      All-Time Peak Record: {peak}", True, YELLOW)
    screen.blit(stats_txt, (10, 35))

    brush_txt = font_ui.render(f"Active Brush: {brush_mode.upper()}  ->  Keys: [0] Single Cell   |  [1] Glider  |   [2] Blinker  |   [K] KAREL", True, CYAN)
    screen.blit(brush_txt, (10, 55))

# --- 4. MAIN PROGRAM CONTROL LOOP ---

def main():
    running = True
    playing = False # Starts paused to allow custom layout drawing
    grid = create_grid()
    
    # Real-time Metrics Trackers
    generation = 0
    peak_population = 0
    brush_mode = "single_cell" 

    while running:
        # Dynamically caps game frames per second based on current simulation state
        clock.tick(15 if playing else 60)
        
        # Track historical global max ecosystem population
        current_pop = get_population(grid)
        if current_pop > peak_population:
            peak_population = current_pop

        # Input Event Listener System (Keyboard & Window commands)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE: 
                    playing = not playing # Toggle runtime state
                if event.key == pygame.K_c:
                    grid = create_grid(False) # Clear grid canvas
                    playing = False
                    generation, peak_population = 0, 0
                if event.key == pygame.K_r:
                    grid = create_grid(True) # Fill randomly
                    generation = 0
                if event.key == pygame.K_ESCAPE:
                    running = False # Exit program immediately
                
                # Brush selection event mapping
                if event.key == pygame.K_0: brush_mode = "single_cell"
                if event.key == pygame.K_1: brush_mode = "glider"
                if event.key == pygame.K_2: brush_mode = "blinker"
                if event.key == pygame.K_k: brush_mode = "karel" # Activates Karel Easter Egg brush

            # Matrix click handling (Fires once per input down click to prevent macro duplication)
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                x, y = pygame.mouse.get_pos()
                col, row = x // TILE_SIZE, y // TILE_SIZE
                if 0 <= row < ROWS and 0 <= col < COLS:
                    if brush_mode in ["glider", "blinker", "karel"]:
                        paste_pattern(grid, row, col, brush_mode)

        # Drag-and-draw mouse event handling (Left-click spawns, Right-click erases)
        if pygame.mouse.get_pressed()[0] and brush_mode == "single_cell":
            x, y = pygame.mouse.get_pos()
            col, row = x // TILE_SIZE, y // TILE_SIZE
            if 0 <= row < ROWS and 0 <= col < COLS:
                grid[row][col] = 1
        elif pygame.mouse.get_pressed()[2]: 
            x, y = pygame.mouse.get_pos()
            col, row = x // TILE_SIZE, y // TILE_SIZE
            if 0 <= row < ROWS and 0 <= col < COLS:
                grid[row][col] = 0

        # Run state update loop sequence
        if playing:
            grid = update_grid(grid)
            generation += 1

        # Render Pipeline Sequence
        draw_grid(screen, grid)
        draw_dashboard(screen, playing, generation, current_pop, peak_population, brush_mode)
        pygame.display.flip() # Swap buffers and push graphics onto output monitor

    pygame.quit()

if __name__ == "__main__":
    main()