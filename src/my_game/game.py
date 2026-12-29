from pathlib import Path
import pygame
import time
import random

pygame.init()
ROOT = Path(__file__).resolve().parent

carImgLoc = ROOT /"racecar.png"
display_width = 800
display_height = 600

black = (0, 0, 0)
white = (255, 255, 255)
randomCol = (180, 255, 90)

gameDisplay = pygame.display.set_mode((display_width, display_height))
pygame.display.set_caption('Car Game')
clock = pygame.time.Clock()

carImg = pygame.image.load(carImgLoc)
carImg = pygame.transform.scale(carImg, (150, 70))
carImg = pygame.transform.rotate(carImg, 90)

car_width, car_height = carImg.get_size()

def obstacles(obsX, obsY, obsW, obsH, obsCol):
    pygame.draw.rect(gameDisplay, obsCol, [obsX, obsY, obsW, obsH])

def car(x,y):
    gameDisplay.blit(carImg, (x, y))

def thingsDodged(count):
    font = pygame.font.SysFont(None, 25)
    text = font.render("Dodged: " + str(count), True, black)
    gameDisplay.blit(text, (0, 0))

def text_object(text, font):
    textSurface = font.render(text, True, black)
    return textSurface, textSurface.get_rect()

def message_display(text):
    largeText = pygame.font.Font("freesansbold.ttf", 115)
    TextSurf, TextRect = text_object(text, largeText)
    TextRect.center = ((display_width/2), (display_height/2))
    gameDisplay.blit(TextSurf, TextRect)
    pygame.display.update()
    time.sleep(2)

def crash():
    message_display("You Crashed!!!")
    game_loop()

def game_loop():
    x = (display_width * 0.2)
    y = (display_height * 0.7)

    x_change = 0
    y_change = 0

    obstacle_start_x = random.randrange(0, display_width, 5)
    obstacle_start_y = -600
    obstacle_color = black
    obstacle_speed = 15
    obstacle_height = random.randrange(40, 100)
    obstacle_width = 100

    obstacle_dodged = 0

    gameExit = False

    while not gameExit:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                gameExit = True

            if gameExit:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change = -10
                elif event.key == pygame.K_RIGHT:
                    x_change = 10
                elif event.key == pygame.K_UP:
                    y_change = -10
                elif event.key == pygame.K_DOWN:
                    y_change = 10

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    x_change = 0
                if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                    y_change = 0

            # print(event)
        
        x += x_change
        y += y_change
        gameDisplay.fill(randomCol)

        obstacles(obstacle_start_x, obstacle_start_y, obstacle_width, obstacle_height, obstacle_color)        
        obstacle_start_y += obstacle_speed
        thingsDodged(obstacle_dodged)
        car(x, y)

        if x > display_width - car_width or x < 0 or y < 0 or y > display_height - car_height:
            crash()

        if obstacle_start_y > display_height:
            obstacle_start_y = 0 - obstacle_height
            obstacle_start_x = random.randrange(0, display_width, 5)
            obstacle_dodged += 1
            obstacle_speed += 1
            obstacle_width += obstacle_dodged * 1.2

        if y < obstacle_start_y + obstacle_height:
            if x > obstacle_start_x and x <= obstacle_start_x + obstacle_width or x + car_width > obstacle_start_x and x + car_width < obstacle_start_x + obstacle_width:
                crash()

        pygame.display.update()
        clock.tick(30)


game_loop()
pygame.quit()
quit()