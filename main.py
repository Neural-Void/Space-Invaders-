import sys

import pygame

import random

from game import Game

pygame.init()

SCREEN_WIDTH = 750
SCREEN_HEIGHT = 700
OFFSET = 50

GREY =(29, 29, 27)
YELLOW = (243, 216, 63)

screen = pygame.display.set_mode((SCREEN_WIDTH + OFFSET, SCREEN_HEIGHT + 2*OFFSET)) #creating display surface object name screen
pygame.display.set_caption("python space invaders") #just giving tittle

clock = pygame.time.Clock() #clock object to control frame rate

game = Game(SCREEN_WIDTH, SCREEN_HEIGHT, OFFSET)

SHOOT_LASER = pygame.USEREVENT
pygame.time.set_timer(SHOOT_LASER, 300)

#Custom timer event spawninf MysteryShip at random intervals (4-8 seconds)

MYSTERYSHIP = pygame.USEREVENT + 1
pygame.time.set_timer(MYSTERYSHIP, random.randint(4000,8000))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit() #just knowing how to stop

        if event.type == SHOOT_LASER and game.run:
            game.alien_shoot_laser()

        #Trigger MysteryShip spawn while game is running and reschule timer

        if event.type == MYSTERYSHIP and game.run:
            game.create_mystery_ship()
            pygame.time.set_timer(MYSTERYSHIP, random.randint(4000,8000))

        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and game.run == False:
            game.reset()
    
    #Updating
    if game.run:
        game.spaceship_group.update()
        game.move_aliens()
        game.alien_lasers_group.update()
        
        #updates active MysteryShip position and off screen bounds 
        
        game.mystery_ship_group.update()
        game.check_for_collisions()



    #Drawing
    screen.fill(GREY) #bg color
    pygame.draw.rect(screen, YELLOW, (10, 10, 780, 780), 2, 0, 60, 60, 60, 60)
    pygame.draw.line(screen, YELLOW, (25, 730), (775, 730),3)
    game.spaceship_group.draw(screen)
    game.spaceship_group.sprite.lasers_group.draw(screen)
    for obstacle in game.obstacles:
        obstacle.blocks_group.draw(screen)
    game.aliens_group.draw(screen)
    game.alien_lasers_group.draw(screen)

    # Draw MysteryShip onto screen if active
    
    game.mystery_ship_group.draw(screen)




    pygame.display.update() #takes all the changes we made in the game objects and draws a picture
    clock.tick(60) #60fps

    
