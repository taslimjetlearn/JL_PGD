
import pygame
import random

pygame.init()

font = pygame.font.SysFont("Times New Roman", 70)
smallfont = pygame.font.SysFont("Times New Roman", 40)

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Egg Catching Game")

clock = pygame.time.Clock()

# Load images
FARMBG = pygame.transform.scale(
    pygame.image.load('farmbg.jpg'), (WIDTH, HEIGHT))

NET = pygame.transform.scale(
    pygame.image.load('electricwire.png'), (WIDTH, HEIGHT))

CHICKEN1 = pygame.transform.scale(
    pygame.image.load('chicken.png'), (60, 60))

CHICKEN2 = pygame.transform.scale(
    pygame.image.load('chicken.png'), (60, 60))

CHICKEN3 = pygame.transform.scale(
    pygame.image.load('chicken.png'), (60, 60))

BASKET = pygame.transform.scale(
    pygame.image.load('basket.png'), (120, 70))

EGG = pygame.transform.scale(
    pygame.image.load('egg.png'), (50, 50))

# Game variables
SCORE = 0
GAME_OVER = False

basketx = 400
baskety = 530
basketspeed = 7

eggs = []
eggspeed = 5

MAXEGGS = 20
EGGSSOFAR = 0

# Egg dropping timer
last_drop_time = 0
DROP_DELAY = 800

# Basket movement functions
def BASKETMOVERIGHT():
    global basketx
    basketx += basketspeed

def BASKETMOVELEFT():
    global basketx
    basketx -= basketspeed

# Drop one egg
def DROP_EGG():
    global EGGSSOFAR

    chicken_x = random.choice([170, 400, 600])

    eggs.append([chicken_x + 5, 150])

    EGGSSOFAR += 1

    print("Egg dropped:", EGGSSOFAR)

# Collision detection
def CHECK_COLLISION():
    global SCORE

    basketrect = BASKET.get_rect(topleft=(basketx, baskety))

    for e in eggs[:]:

        eggrect = EGG.get_rect(topleft=(e[0], e[1]))

        if basketrect.colliderect(eggrect):

            SCORE += 5
            eggs.remove(e)

            print("Egg caught!")

        elif e[1] > HEIGHT:

            eggs.remove(e)

            print("Egg missed!")

# Main game loop
while not GAME_OVER:

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            GAME_OVER = True

    # Move basket using keyboard
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        BASKETMOVELEFT()

    if keys[pygame.K_RIGHT]:
        BASKETMOVERIGHT()

    # Keep basket inside screen
    if basketx < 0:
        basketx = 0

    if basketx > WIDTH - BASKET.get_width():
        basketx = WIDTH - BASKET.get_width()

    # Drop eggs one by one
    current_time = pygame.time.get_ticks()

    if EGGSSOFAR < MAXEGGS and len(eggs) == 0:

        if current_time - last_drop_time > DROP_DELAY:

            DROP_EGG()
            last_drop_time = current_time

    # Move eggs downwards
    for e in eggs:

        e[1] += eggspeed

    # Check collision
    CHECK_COLLISION()

    # Display background
    screen.blit(FARMBG, (0, 0))

    # Display chickens
    screen.blit(CHICKEN1, (170, 90))
    screen.blit(CHICKEN2, (400, 100))
    screen.blit(CHICKEN3, (600, 100))

    # Display electric wire
    screen.blit(NET, (0, 110))

    # Display eggs
    for e in eggs:
        screen.blit(EGG, (e[0], e[1]))

    # Display basket
    screen.blit(BASKET, (basketx, baskety))

    # Display score
    scoremsg = smallfont.render(
        "Score: " + str(SCORE), True, (255, 255, 255))

    eggmsg = smallfont.render(
        "Eggs: " + str(EGGSSOFAR) + "/20", True, (255, 255, 255))

    screen.blit(scoremsg, (20, 20))
    screen.blit(eggmsg, (600, 20))

    # Check if all 20 eggs have finished
    if EGGSSOFAR == MAXEGGS and len(eggs) == 0:

        gameovermsg = font.render(
            "GAME OVER", True, (255, 255, 0))

        finalmsg = smallfont.render(
            "Final Score: " + str(SCORE), True, (255, 0, 0))

        screen.blit(gameovermsg, (200, 250))
        screen.blit(finalmsg, (280, 340))

    pygame.display.update()

    # Maintain 60 frames per second
    clock.tick(60)

pygame.quit()