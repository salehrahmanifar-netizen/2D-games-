import pygame
import sys
pygame.init()

# Colours
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Screen settings
WIDTH = 500
HEIGHT = 800
FPS = 90
screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Robot")

done = False
clock = pygame.time.Clock()

# Player
class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((50,50))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH/2
        self.rect.bottom = HEIGHT - 10
        self.speedx = 0

    def update(self):
        self.rect.x += self.speedx
        if player.rect.left < 0:
            player.rect.left = 0
        if player.rect.right > WIDTH:
            player.rect.right = WIDTH

player = Player()
all_sprites = pygame.sprite.Group()
all_sprites.add(player)

# Game loop
while not done:

    clock.tick(FPS)

    # Process inputs/events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                player.speedx = -10
            if event.key == pygame.K_DOWN:
                player.speedx = 10
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_UP:
                player.speedx = 0
            if event.key == pygame.K_DOWN:
                player.speedx = 0
    
    
    # Update
    all_sprites.update()
    
    # Draw
    screen.fill(GREEN)
    all_sprites.draw(screen)

    # Flip the display
    pygame.display.flip()

pygame.quit()
