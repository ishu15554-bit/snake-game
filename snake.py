import pygame
import random
import sys


# INITIALIZATION


pygame.init()

# Screen settings
WIDTH, HEIGHT = 700, 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neon Snake | Student Project")

clock = pygame.time.Clock()

# Game settings
SNAKE_BLOCK = 12
SNAKE_SPEED = 15


# COLORS


BLACK = (10, 10, 10)
GREEN = (0, 255, 120)
DARK_GREEN = (0, 180, 90)
RED = (255, 80, 80)
LIGHT_RED = (255, 150, 150)
WHITE = (220, 220, 220)


# FONTS


FONT_SMALL = pygame.font.SysFont("consolas", 20)
FONT_BIG = pygame.font.SysFont("consolas", 32)
FONT_TITLE = pygame.font.SysFont("consolas", 40, bold=True)



# DRAW SNAKE


def draw_snake(snake):
    for index, position in enumerate(snake):

        # Head is brighter than body
        color = GREEN if index == len(snake) - 1 else DARK_GREEN

        pygame.draw.rect(
            screen,
            color,
            (
                position[0],
                position[1],
                SNAKE_BLOCK,
                SNAKE_BLOCK
            ),
            border_radius=4
        )



# DRAW FOOD


def draw_food(x, y):
    center_x = int(x + SNAKE_BLOCK / 2)
    center_y = int(y + SNAKE_BLOCK / 2)

    pygame.draw.circle(
        screen,
        RED,
        (center_x, center_y),
        SNAKE_BLOCK // 2 + 3
    )

    pygame.draw.circle(
        screen,
        LIGHT_RED,
        (center_x, center_y),
        SNAKE_BLOCK // 2
    )


# SCORE


def show_score(score):
    text = FONT_SMALL.render(
        f"Score: {score}",
        True,
        WHITE
    )

    screen.blit(text, (15, 10))



# MESSAGE


def show_message(message):
    text = FONT_BIG.render(
        message,
        True,
        WHITE
    )

    text_rect = text.get_rect(
        center=(WIDTH // 2, HEIGHT // 2)
    )

    screen.blit(text, text_rect)



# CREATE FOOD

def create_food():
    food_x = random.randrange(
        0,
        WIDTH - SNAKE_BLOCK,
        SNAKE_BLOCK
    )

    food_y = random.randrange(
        0,
        HEIGHT - SNAKE_BLOCK,
        SNAKE_BLOCK
    )

    return food_x, food_y



# GAME LOOP


def game_loop():

    # Starting position
    x = WIDTH // 2
    y = HEIGHT // 2

    # Initial movement
    dx = SNAKE_BLOCK
    dy = 0

    # Snake
    snake = []
    length = 1

    # Food
    food_x, food_y = create_food()

    game_over = False

    while not game_over:

        
        # EVENTS
        

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT and dx == 0:
                    dx = -SNAKE_BLOCK
                    dy = 0

                elif event.key == pygame.K_RIGHT and dx == 0:
                    dx = SNAKE_BLOCK
                    dy = 0

                elif event.key == pygame.K_UP and dy == 0:
                    dx = 0
                    dy = -SNAKE_BLOCK

                elif event.key == pygame.K_DOWN and dy == 0:
                    dx = 0
                    dy = SNAKE_BLOCK

        
        # UPDATE POSITION
        

        x += dx
        y += dy

        
        # WALL COLLISION
        

        if (
            x < 0
            or x >= WIDTH
            or y < 0
            or y >= HEIGHT
        ):
            game_over = True
            continue

        
        # ADD NEW HEAD
        

        head = [x, y]
        snake.append(head)

        # Maintain snake length
        if len(snake) > length:
            snake.pop(0)

        
        # SELF COLLISION
        

        if head in snake[:-1]:
            game_over = True
            continue

    
        # FOOD COLLISION
        

        if x == food_x and y == food_y:

            length += 1

            food_x, food_y = create_food()

        
        # DRAW
        

        screen.fill(BLACK)

        draw_food(food_x, food_y)
        draw_snake(snake)
        show_score(length - 1)

        pygame.display.update()

        clock.tick(SNAKE_SPEED)

    return length - 1



# GAME OVER SCREEN


def game_over_screen(score):

    while True:

        screen.fill(BLACK)

        title = FONT_TITLE.render(
            "GAME OVER",
            True,
            RED
        )

        score_text = FONT_SMALL.render(
            f"Final Score: {score}",
            True,
            WHITE
        )

        restart_text = FONT_SMALL.render(
            "Press R to Restart",
            True,
            GREEN
        )

        quit_text = FONT_SMALL.render(
            "Press Q to Quit",
            True,
            WHITE
        )

        # Center elements
        screen.blit(
            title,
            title.get_rect(
                center=(WIDTH // 2, HEIGHT // 2 - 80)
            )
        )

        screen.blit(
            score_text,
            score_text.get_rect(
                center=(WIDTH // 2, HEIGHT // 2 - 30)
            )
        )

        screen.blit(
            restart_text,
            restart_text.get_rect(
                center=(WIDTH // 2, HEIGHT // 2 + 20)
            )
        )

        screen.blit(
            quit_text,
            quit_text.get_rect(
                center=(WIDTH // 2, HEIGHT // 2 + 55)
            )
        )

        pygame.display.update()

    
        # GAME OVER EVENTS
    

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_r:
                    return

                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

        clock.tick(30)



# MAIN PROGRAM


def main():

    while True:

        final_score = game_loop()

        game_over_screen(final_score)


# RUN PROGRAM

if __name__ == "__main__":
    main()