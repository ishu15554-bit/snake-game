import pygame
import random
import sys

pygame.init()

# Screen
WIDTH, HEIGHT = 700, 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neon Snake 🐍 | Student Friendly")

# Colors
BLACK = (10, 10, 10)
GREEN = (0, 255, 120)
DARK_GREEN = (0, 180, 90)
RED = (255, 80, 80)
WHITE = (220, 220, 220)

clock = pygame.time.Clock()
snake_block = 12
snake_speed = 15

font_small = pygame.font.SysFont("consolas", 20)
font_big = pygame.font.SysFont("consolas", 32)


def draw_snake(snake_list):
    for i, pos in enumerate(snake_list):
        color = GREEN if i == len(snake_list) - 1 else DARK_GREEN
        pygame.draw.rect(screen, color, [pos[0], pos[1], snake_block, snake_block], border_radius=4)


def draw_food(x, y):
    pygame.draw.circle(screen, RED, (int(x + snake_block/2), int(y + snake_block/2)), snake_block//2 + 3)
    pygame.draw.circle(screen, (255, 150, 150), (int(x + snake_block/2), int(y + snake_block/2)), snake_block//2)


def show_score(score):
    text = font_small.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (15, 10))


def show_message(msg):
    text = font_big.render(msg, True, WHITE)
    screen.blit(text, (WIDTH//2 - 200, HEIGHT//2 - 40))


def gameLoop():
    x = WIDTH // 2
    y = HEIGHT // 2
    dx, dy = 0, 0

    snake = []
    length = 1

    foodx = random.randrange(0, WIDTH - snake_block, snake_block)
    foody = random.randrange(0, HEIGHT - snake_block, snake_block)

    game_over = False

    while not game_over:
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    dx, dy = -snake_block, 0
                elif event.key == pygame.K_RIGHT:
                    dx, dy = snake_block, 0
                elif event.key == pygame.K_UP:
                    dx, dy = 0, -snake_block
                elif event.key == pygame.K_DOWN:
                    dx, dy = 0, snake_block

        x += dx
        y += dy

        # Wall collision
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            return

        head = [x, y]
        snake.append(head)
        if len(snake) > length:
            snake.pop(0)

        # Self collision
        if head in snake[:-1]:
            return

        # Eat food
        if x == foodx and y == foody:
            length += 1
            foodx = random.randrange(0, WIDTH - snake_block, snake_block)
            foody = random.randrange(0, HEIGHT - snake_block, snake_block)

        draw_food(foodx, foody)
        draw_snake(snake)
        show_score(length - 1)

        pygame.display.update()
        clock.tick(snake_speed)


while True:
    gameLoop()
    screen.fill(BLACK)
    show_message("Game Over! Press R to Restart or Q to Quit")
    pygame.display.update()

    wait = True
    while wait:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    wait = False
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()
