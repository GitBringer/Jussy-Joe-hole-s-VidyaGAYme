# game.py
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
        # Update all sprites (this calls the Player's update method)
        all_sprites.update()
        
        # --- C. Drawing / Rendering ---
        # 1. Fill the screen with a background color (clears the previous frame)
        screen.fill(BLACK)
        
        # 2. Draw all game objects (all sprites)
        all_sprites.draw(screen)

        # 3. Update the entire screen to show what we drew
        pygame.display.flip()

        # --- D. Clock Tick ---
        # Controls the game speed
        clock.tick(FPS)

# --- 5. Start the Game ---
if __name__ == "__main__":
    game_loop()

