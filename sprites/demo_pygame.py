#!/usr/bin/env python3
"""
Mimi Animation Demo - Pygame Version
A standalone application to test the Mimi running animation

Controls:
- SPACE: Play/Pause
- RIGHT ARROW: Next frame
- LEFT ARROW: Previous frame
- UP ARROW: Increase speed
- DOWN ARROW: Decrease speed
- 1-5: Change background
- R: Reset animation
- Q/ESC: Quit
"""

import pygame
import sys
import os

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 600
FRAME_WIDTH = 80
FRAME_HEIGHT = 80
TOTAL_FRAMES = 9
FRAME_PADDING = 2
FPS_DEFAULT = 10

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
DARK_GRAY = (50, 50, 50)
GREEN = (74, 124, 60)
DARK_GREEN = (61, 102, 50)
SAND = (232, 212, 160)
DARK_SAND = (212, 192, 144)
BLUE = (102, 126, 234)
GOLD = (255, 215, 0)

class MimiDemo:
    def __init__(self):
        # Setup display
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Mimi Running Animation Demo")
        self.clock = pygame.time.Clock()

        # Load sprites
        self.sprite_sheet = None
        self.individual_frames = []
        self.load_sprites()

        # Animation state
        self.current_frame = 0
        self.is_playing = True
        self.fps = FPS_DEFAULT
        self.scale = 2.0
        self.background = 'light'
        self.x_pos = 0
        self.frame_timer = 0

        # Font
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_small = pygame.font.Font(None, 24)

    def load_sprites(self):
        """Load sprite sheet and individual frames"""
        try:
            # Load sprite sheet
            sprite_path = "mimi_run_spritesheet.png"
            if os.path.exists(sprite_path):
                self.sprite_sheet = pygame.image.load(sprite_path).convert_alpha()
                print(f"✓ Loaded sprite sheet: {sprite_path}")
            else:
                print(f"✗ Sprite sheet not found: {sprite_path}")

            # Load individual frames
            for i in range(1, TOTAL_FRAMES + 1):
                frame_path = f"final_sprites/mimi_run_{i:02d}.png"
                if os.path.exists(frame_path):
                    frame = pygame.image.load(frame_path).convert_alpha()
                    self.individual_frames.append(frame)
                else:
                    print(f"✗ Frame not found: {frame_path}")

            if len(self.individual_frames) == TOTAL_FRAMES:
                print(f"✓ Loaded all {TOTAL_FRAMES} individual frames")
            else:
                print(f"⚠ Warning: Only loaded {len(self.individual_frames)}/{TOTAL_FRAMES} frames")

        except Exception as e:
            print(f"Error loading sprites: {e}")
            sys.exit(1)

    def draw_background(self, surface, rect):
        """Draw different background styles"""
        if self.background == 'light':
            surface.fill(GRAY, rect)
        elif self.background == 'dark':
            surface.fill(DARK_GRAY, rect)
        elif self.background == 'grass':
            surface.fill(GREEN, rect)
            # Add grass pattern
            for x in range(rect.left, rect.right, 40):
                grass_rect = pygame.Rect(x, rect.bottom - 80, 40, 80)
                surface.fill(DARK_GREEN, grass_rect)
        elif self.background == 'desert':
            surface.fill(SAND, rect)
            # Add sand dunes
            for x in range(rect.left, rect.right, 60):
                dune_rect = pygame.Rect(x, rect.bottom - 60, 60, 60)
                surface.fill(DARK_SAND, dune_rect)
        elif self.background == 'grid':
            surface.fill((240, 240, 240), rect)
            # Draw grid
            for x in range(rect.left, rect.right, 20):
                pygame.draw.line(surface, (200, 200, 200), (x, rect.top), (x, rect.bottom))
            for y in range(rect.top, rect.bottom, 20):
                pygame.draw.line(surface, (200, 200, 200), (rect.left, y), (rect.right, y))

    def get_frame_from_sheet(self, frame_index):
        """Extract a single frame from the sprite sheet"""
        if self.sprite_sheet is None:
            return None

        x = frame_index * (FRAME_WIDTH + FRAME_PADDING)
        y = 0
        rect = pygame.Rect(x, y, FRAME_WIDTH, FRAME_HEIGHT)
        frame = pygame.Surface((FRAME_WIDTH, FRAME_HEIGHT), pygame.SRCALPHA)
        frame.blit(self.sprite_sheet, (0, 0), rect)
        return frame

    def draw_sprite(self, surface, x, y, scale=1.0):
        """Draw the current frame at specified position and scale"""
        frame = None

        # Try to get frame from individual files first
        if self.current_frame < len(self.individual_frames):
            frame = self.individual_frames[self.current_frame]
        # Fallback to sprite sheet
        elif self.sprite_sheet is not None:
            frame = self.get_frame_from_sheet(self.current_frame)

        if frame:
            scaled_size = (int(FRAME_WIDTH * scale), int(FRAME_HEIGHT * scale))
            scaled_frame = pygame.transform.scale(frame, scaled_size)
            surface.blit(scaled_frame, (x, y))

    def draw_ui(self):
        """Draw user interface elements"""
        # Title
        title = self.font_large.render("Mimi Running Animation", True, WHITE)
        title_shadow = self.font_large.render("Mimi Running Animation", True, BLACK)
        self.screen.blit(title_shadow, (52, 12))
        self.screen.blit(title, (50, 10))

        # Status bar
        y_offset = 60
        status_text = "PLAYING" if self.is_playing else "PAUSED"
        status_color = GREEN if self.is_playing else (255, 100, 100)

        info_items = [
            f"Status: {status_text}",
            f"Frame: {self.current_frame + 1}/{TOTAL_FRAMES}",
            f"FPS: {self.fps}",
            f"Scale: {self.scale:.1f}x",
            f"Background: {self.background.title()}"
        ]

        x_offset = 20
        for item in info_items:
            text = self.font_small.render(item, True, WHITE)
            bg_rect = pygame.Rect(x_offset - 5, y_offset - 3, text.get_width() + 10, text.get_height() + 6)
            pygame.draw.rect(self.screen, (0, 0, 0, 128), bg_rect, border_radius=5)
            self.screen.blit(text, (x_offset, y_offset))
            x_offset += text.get_width() + 30

        # Controls help
        help_y = WINDOW_HEIGHT - 120
        help_texts = [
            "SPACE: Play/Pause  |  ← →: Frame  |  ↑ ↓: Speed  |  1-5: Background  |  R: Reset  |  Q/ESC: Quit"
        ]

        for i, text in enumerate(help_texts):
            rendered = self.font_small.render(text, True, WHITE)
            bg_rect = pygame.Rect(WINDOW_WIDTH // 2 - rendered.get_width() // 2 - 10,
                                  help_y + i * 25 - 3,
                                  rendered.get_width() + 20,
                                  rendered.get_height() + 6)
            pygame.draw.rect(self.screen, (0, 0, 0, 180), bg_rect, border_radius=5)
            self.screen.blit(rendered, (WINDOW_WIDTH // 2 - rendered.get_width() // 2, help_y + i * 25))

        # Frame grid at bottom
        grid_y = WINDOW_HEIGHT - 90
        grid_x_start = WINDOW_WIDTH // 2 - (TOTAL_FRAMES * 35) // 2

        for i in range(TOTAL_FRAMES):
            x = grid_x_start + i * 35
            frame_rect = pygame.Rect(x, grid_y, 30, 30)

            # Highlight current frame
            if i == self.current_frame:
                pygame.draw.rect(self.screen, GOLD, frame_rect.inflate(6, 6), 3, border_radius=3)
            else:
                pygame.draw.rect(self.screen, WHITE, frame_rect, 2, border_radius=3)

            # Draw mini frame
            if i < len(self.individual_frames):
                mini_frame = pygame.transform.scale(self.individual_frames[i], (28, 28))
                self.screen.blit(mini_frame, (x + 1, grid_y + 1))

            # Frame number
            num_text = self.font_small.render(str(i + 1), True, WHITE)
            self.screen.blit(num_text, (x + 15 - num_text.get_width() // 2, grid_y - 20))

    def update(self, dt):
        """Update animation state"""
        if self.is_playing:
            self.frame_timer += dt

            if self.frame_timer >= 1.0 / self.fps:
                self.current_frame = (self.current_frame + 1) % TOTAL_FRAMES
                self.frame_timer = 0

        # Update running position
        self.x_pos += 100 * dt
        if self.x_pos > WINDOW_WIDTH + FRAME_WIDTH * self.scale:
            self.x_pos = -FRAME_WIDTH * self.scale

    def handle_events(self):
        """Handle user input"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_q, pygame.K_ESCAPE):
                    return False

                elif event.key == pygame.K_SPACE:
                    self.is_playing = not self.is_playing

                elif event.key == pygame.K_RIGHT:
                    self.current_frame = (self.current_frame + 1) % TOTAL_FRAMES

                elif event.key == pygame.K_LEFT:
                    self.current_frame = (self.current_frame - 1) % TOTAL_FRAMES

                elif event.key == pygame.K_UP:
                    self.fps = min(30, self.fps + 1)

                elif event.key == pygame.K_DOWN:
                    self.fps = max(1, self.fps - 1)

                elif event.key == pygame.K_r:
                    self.current_frame = 0
                    self.x_pos = 0

                elif event.key == pygame.K_1:
                    self.background = 'light'
                elif event.key == pygame.K_2:
                    self.background = 'dark'
                elif event.key == pygame.K_3:
                    self.background = 'grass'
                elif event.key == pygame.K_4:
                    self.background = 'desert'
                elif event.key == pygame.K_5:
                    self.background = 'grid'

                elif event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS:
                    self.scale = min(4.0, self.scale + 0.5)
                elif event.key == pygame.K_MINUS:
                    self.scale = max(0.5, self.scale - 0.5)

        return True

    def draw(self):
        """Draw everything"""
        # Background
        self.screen.fill(BLUE)

        # Main animation area
        main_rect = pygame.Rect(50, 100, WINDOW_WIDTH - 100, 300)
        self.draw_background(self.screen, main_rect)
        pygame.draw.rect(self.screen, WHITE, main_rect, 3, border_radius=10)

        # Draw running Mimi
        y = main_rect.centery - (FRAME_HEIGHT * self.scale) // 2
        self.draw_sprite(self.screen, self.x_pos, y, self.scale)

        # Side comparison boxes
        comparison_y = 420
        scales_and_x = [(1.0, 100), (2.0, 300), (3.0, 550)]

        for scale, x in scales_and_x:
            size = int(FRAME_WIDTH * scale)
            box_rect = pygame.Rect(x, comparison_y, size + 20, size + 20)
            self.draw_background(self.screen, box_rect)
            pygame.draw.rect(self.screen, WHITE, box_rect, 2, border_radius=5)

            self.draw_sprite(self.screen, x + 10, comparison_y + 10, scale)

            # Label
            label = self.font_small.render(f"{scale:.0f}x", True, WHITE)
            self.screen.blit(label, (x + size // 2, comparison_y - 25))

        # UI overlay
        self.draw_ui()

    def run(self):
        """Main game loop"""
        running = True
        dt = 0

        print("\n" + "="*50)
        print("Mimi Animation Demo Running!")
        print("="*50)
        print("\nControls:")
        print("  SPACE: Play/Pause")
        print("  ← →: Navigate frames")
        print("  ↑ ↓: Adjust speed")
        print("  1-5: Change background")
        print("  + -: Adjust scale")
        print("  R: Reset")
        print("  Q/ESC: Quit")
        print("="*50 + "\n")

        while running:
            running = self.handle_events()
            self.update(dt)
            self.draw()

            pygame.display.flip()
            dt = self.clock.tick(60) / 1000.0  # 60 FPS cap

        pygame.quit()
        print("\nDemo closed. Thanks for testing!")

def main():
    # Check if running in correct directory
    if not os.path.exists("mimi_run_spritesheet.png"):
        print("Error: Sprite files not found!")
        print("Please run this script from the sprites directory:")
        print("  cd /Users/loicdeniel/Dev/Mimigame/sprites")
        print("  python3 demo_pygame.py")
        sys.exit(1)

    # Check if pygame is installed
    try:
        import pygame
    except ImportError:
        print("Error: Pygame not installed!")
        print("Install it with: pip3 install pygame")
        sys.exit(1)

    demo = MimiDemo()
    demo.run()

if __name__ == "__main__":
    main()
