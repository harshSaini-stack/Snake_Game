import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen size
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Snake settings
BLOCK_SIZE = 20
snake = [(100, 100), (80, 100), (60, 100)]
direction = "RIGHT"

# Food
food = (random.randrange(0, WIDTH, BLOCK_SIZE),
        random.randrange(0, HEIGHT, BLOCK_SIZE))

# Clock
clock = pygame.time.Clock()
speed = 10

def draw_snake(snake):
    for block in snake:
        pygame.draw.rect(screen, GREEN,
                         (block[0], block[1], BLOCK_SIZE, BLOCK_SIZE))

def game_loop():
    global direction, food

    while True:
        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"
                elif event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"
                elif event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"
                elif event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"

        # Move snake
        x, y = snake[0]
        if direction == "UP":
            y -= BLOCK_SIZE
        elif direction == "DOWN":
            y += BLOCK_SIZE
        elif direction == "LEFT":
            x -= BLOCK_SIZE
        elif direction == "RIGHT":
            x += BLOCK_SIZE

        new_head = (x, y)

        # Collision with wall or self
        if (x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT
                or new_head in snake):
            pygame.quit()
            sys.exit()

        snake.insert(0, new_head)

        # Eat food
        if new_head == food:
            food = (random.randrange(0, WIDTH, BLOCK_SIZE),
                    random.randrange(0, HEIGHT, BLOCK_SIZE))
        else:
            snake.pop()

        # Draw
        screen.fill(BLACK)
        draw_snake(snake)
        pygame.draw.rect(screen, RED,
                         (food[0], food[1], BLOCK_SIZE, BLOCK_SIZE))
        pygame.display.update()

        clock.tick(speed)

game_loop()
