import sys

import pygame
from pygame.locals import *

pygame.init()

fps = 80
fpsClock = pygame.time.Clock()

width, height = 600, 480
screen = pygame.display.set_mode((width, height))

# Load image
alienImg = pygame.image.load(r"C:\users\Saleh.Rahmanifar\Downloads\picture.png")



xPos = 0
yPos = 0
xSpeed = 100
ySpeed = 100



# Game loop.
while True:
  screen.fill((0, 0, 0))

  for event in pygame.event.get():
    if event.type == QUIT:
      pygame.quit()
      sys.exit()

  # Update.

  # Draw.
  # Display image
  screen.blit(alienImg, (0,0))

  pygame.display.flip()
  fpsClock.tick(fps)
