import pygame
from random import randint, uniform
from math import sqrt
from time import time

class ball:
        def __init__(self):
            self.color = (randint(0, 255), randint(0, 255), randint(0, 255))
            self.x = 400
            self.y = 400
            self.dx = uniform(-10, 10)
            self.dy = uniform(-10, 10)

        def applyDirectionX(self):
             self.x += self.dx

        def applyDirectionY(self):
             self.y += self.dy


def diplayDebugInfo():
    nBallsText = "number of ball: " + str(len(balls))
    fps = "FPS:" + str(round(1 / (time() - start), 2))
    screen.blit(font.render(nBallsText, True, (255, 255, 255)), (0,0))
    screen.blit(font.render(fps, True, (255, 255, 255)), (0,20))


# ======================================    initialize pygame   ======================================
pygame.init()
pygame.font.init()
screenWidth = 800
screenHeight = 800
screen = pygame.display.set_mode((screenWidth, screenHeight))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)
ballDistanceFromCenter = 0
balls = [ball()]

running = True
while running:
    start = time()  # get start time (to calculate fps)
    screen.fill((0, 0, 0))  # fill background with black color
    pygame.draw.circle(screen, (255, 255, 255), (400, 400), 350, 3) # draw big white circle

    for index, b in enumerate(balls):
        pygame.draw.circle(screen, b.color, (b.x, b.y), 10, 11)
        ballDistanceFromCenter = sqrt(pow(b.x - 400, 2) + pow(b.y - 400, 2))    #calculate ball distance from center

        if(ballDistanceFromCenter >= 330):  # check if ball touched white circle border
            balls.pop(index)    # delte ball which touched border
            balls.append(ball())    # spawn new ball
            balls.append(ball())    # spawn new ball

        b.applyDirectionX() # move ball
        b.applyDirectionY() # move ball
        

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    clock.tick(60)
    diplayDebugInfo()
    pygame.display.flip()


pygame.quit()