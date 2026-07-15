import random
import sys

import pygame

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
FPS = 60
FONT_SIZE = 40
WORD_LIST = ["python", "guitar", "rabbit", "purple", "window"]

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Set up the game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Word Guessing Game")
clock = pygame.time.Clock()

# Load fonts
font = pygame.font.Font(None, FONT_SIZE)

# Select a random word from the list
selected_word = random.choice(WORD_LIST)
guessed_word = ["_"] * len(selected_word)

# Game loop
chances_left = 3
running = True

print(selected_word)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key >= pygame.K_a and event.key <= pygame.K_z:
                letter = chr(event.key)
                if letter in selected_word:
                    for i in range(len(selected_word)):
                        if selected_word[i] == letter:
                            guessed_word[i] = letter
                else:
                    chances_left -= 1

    screen.fill(BLACK)

    # Display guessed word
    word_text = font.render(" ".join(guessed_word), True, WHITE)
    screen.blit(
        word_text, (WIDTH // 2 - word_text.get_width() // 2, HEIGHT // 2 - FONT_SIZE)
    )

    # Display chances left
    chances_text = font.render(f"Chances left: {chances_left}", True, WHITE)
    screen.blit(chances_text, (10, 10))

    pygame.display.flip()

    # Check for win or lose
    if "_" not in guessed_word:
        result_text = font.render("You guessed the word! You win!", True, WHITE)
        screen.blit(
            result_text,
            (WIDTH // 2 - result_text.get_width() // 2, HEIGHT // 2 + FONT_SIZE),
        )
        pygame.display.flip()
        pygame.time.delay(2000)
        running = False
    elif chances_left == 0:
        result_text = font.render(
            f"You ran out of chances. The word was {selected_word}. You lose!",
            True,
            WHITE,
        )
        screen.blit(
            result_text,
            (WIDTH // 2 - result_text.get_width() // 2, HEIGHT // 2 + FONT_SIZE),
        )
        pygame.display.flip()
        pygame.time.delay(2000)
        running = False

    clock.tick(FPS)

# Quit Pygame
pygame.quit()
sys.exit()
