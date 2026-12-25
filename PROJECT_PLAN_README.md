# 📜 Project Plan: Galaga Clone (Bionic)

**Project Status:** **CORE MECHANICS WORKING (Player Movement Achieved)**
**Goal:** Create a fully playable, arcade-style shooter game similar to Galaga.
**Target Platform:** Python 3 with Pygame-CE.

---

#### 🛠️ I. Project Scope & Tech Stack

*   **Language:** Python
*   **Engine/Library:** Pygame-CE
*   **Current MVP:** Player movement (Left/Right) and basic game loop functionality.
*   **Future Scope (To Be Added):**
    1.  Player Shooting (Bullets)
    2.  Enemy Spawning and Movement
    3.  Collision Detection (Bullet vs. Enemy, Player vs. Enemy)
    4.  Scoring System & HUD
    5.  Enemy Patterns & Boss Encounters

---

#### 🚀 II. Current Code Base (`game.py`)

The current version of the game is functional and contains the player's movement logic.

\`\`\`python
import pygame
import sys

# --- 1. Initialization ---
pygame.init()

# --- 2. Constants & Configuration ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
CAPTION = "Galaga Clone: Project Bionic"
FPS = 60

# Colors (RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(CAPTION)
clock = pygame.time.Clock()

# --- 3. Game Object Classes ---
class Player(pygame.sprite.Sprite):
    def __init__(self):
        # Player size and initial position
        super().__init__()
        self.image = pygame.Surface([50, 30]) # 50 pixels wide, 30 pixels tall
        self.image.fill(BLUE) # The ship is blue
        self.rect = self.image.get_rect()
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 20
        self.speed = 6

    def update(self):
        # Get the current state of all keys pressed
        keys = pygame.key.get_pressed()
        
        # Handle movement based on input
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed

        # Keep the player confined within the screen boundaries
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH


# --- 4. The Main Game Loop ---
def game_loop():
    global running
    running = True
    
    # Initialize game sprites
    all_sprites = pygame.sprite.Group()
    player = Player()
    all_sprites.add(player)
    
    # Main game loop
    while running:
        # --- A. Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
        # --- B. Game Logic Update ---
        all_sprites.update()
        
        # --- C. Drawing / Rendering ---
        screen.fill(BLACK)
        all_sprites.draw(screen)

        # --- D. Update the entire screen ---
        pygame.display.flip()

        # --- E. Clock Tick ---
        clock.tick(FPS)

# --- 5. Start the Game ---
if __name__ == "__main__":
    game_loop()
\`\`\`

#### 🛣️ III. Next Steps (The Immediate Focus)

Our next and most critical task is to implement the **Shooting Mechanic**.

**Action Items for Next Session:**
1.  **Implement Bullet Class:** Create a \`Bullet\` sprite class.
2.  **Implement Shooting Logic:** Modify the \`game_loop\` event handling to detect a key press (like the Spacebar) and spawn a new \`Bullet\` object.
3.  **Update & Draw:** Update the bullet's position every frame and draw it on the screen.
4.  **Collision Prep:** Prepare the code for collision detection between the bullet and enemies.