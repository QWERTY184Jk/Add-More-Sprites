import pygame
import random

pygame.init()

# Screen
screen = pygame.display.set_mode((800, 600))

# Player
player = pygame.Rect(100, 100, 50, 50)

# Enemies
enemies = []
for i in range(7):
    x = random.randint(0, 750)
    y = random.randint(0, 550)
    enemies.append(pygame.Rect(x, y, 50, 50))

# Score
score = 0

running = True
while running:

    # Quit game
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5
    if keys[pygame.K_UP]:
        player.y -= 5
    if keys[pygame.K_DOWN]:
        player.y += 5

    # Collision check
    for enemy in enemies:
        if player.colliderect(enemy):
            score += 1

            # Move enemy to random position
            enemy.x = random.randint(0, 750)
            enemy.y = random.randint(0, 550)

    # Draw
    screen.fill((255, 255, 255))

    pygame.draw.rect(screen, (0, 0, 255), player)

    for enemy in enemies:
        pygame.draw.rect(screen, (255, 0, 0), enemy)

    pygame.display.set_caption("Score: " + str(score))

    pygame.display.update()

pygame.quit()