
import pygame

clock=pygame.time.Clock()

pygame.init()
screen = pygame.display.set_mode((1000,350))
                                 #,flags=pygame.NOFRAME)

pygame.display.set_caption("Dungeon_Game")

icon=pygame.image.load("images/icon_1.png").convert_alpha()
pygame.display.set_icon(icon)



background_1=pygame.image.load("background/big_background.png").convert_alpha()


#PLAYER
player_walk_right=[
        pygame.image.load("main_player/player_right/right_1.png").convert_alpha(),
        pygame.image.load("main_player/player_right/right_2.png").convert_alpha(),
        pygame.image.load("main_player/player_right/right_3.png").convert_alpha(),
        pygame.image.load("main_player/player_right/right_4.png").convert_alpha()
    ]

player_walk_left =[
        pygame.image.load("main_player/player_left/left_1.png").convert_alpha(),
        pygame.image.load("main_player/player_left/left_2.png").convert_alpha(),
        pygame.image.load("main_player/player_left/left_3.png").convert_alpha(),
        pygame.image.load("main_player/player_left/left_4.png").convert_alpha()

    ]

player_walk = 0

background_2 = 0

player_speed = 5
player_x = 205
player_y = 205

is_jump = False
jump_cound = 10

#Sword
sword_right = pygame.image.load("main_player/sword_right.png").convert_alpha()
sword_right_list = []
sword_left = 10



#ENEMY
orc_1 = pygame.image.load("enemy/orc.png").convert_alpha()
ghost = pygame.image.load("enemy/ghost.png").convert_alpha()

orc_timer = pygame.USEREVENT + 1
ghost_timer = pygame.USEREVENT + 1

pygame.time.set_timer(orc_timer, 10000)
pygame.time.set_timer(ghost_timer, 10000)

orc_list = []
ghost_list= []

#OBJECTS
wood = pygame.image.load("objects/wood.png").convert_alpha()
wood_x = 100
wood_y = 100
#Castle
castle = pygame.image.load("objects/castle.png").convert_alpha()
castle_x = 1500
castle_y = 0
door = pygame.image.load("objects/door.png")
door_x = 1600
door_y = 188
castle_background = pygame.image.load("background/castle_background_enter2.jpg").convert()
castle_background_x = 0


main_sound= pygame.mixer.Sound("sound/main_sound_2.mp3")
main_sound.play()

myfont = pygame.font.Font("fonts/SixtyfourConvergence-Regular.ttf", 40)


#START
START=True
main_text = myfont.render("Wellcome", True , "Red")
start_text = myfont.render("Start", True, "Blue")
START_Button = start_text.get_rect(topleft = (325,130))
#DEAD
DEAD = False
DEAD_text = myfont.render("You are DEAD", True, "Red")
#RESTAR
RESTART = myfont.render("Restart?", True, "Blue")
RESTART_Button = RESTART.get_rect(topleft=(325,175))
#OUT
out_text = myfont.render("Out?", True, "Blue")
OUT_Button = out_text.get_rect(topleft=(325,200))
#END
END = False
END_text = myfont.render("Level completed", True, "Red")
#Level2
level2 = False
level2_text = myfont.render("Next?",True,"Blue")
level2_Button = level2_text.get_rect(topleft=(325,200))

#START_MENU
start_running = True
running=False
while start_running:
    screen.blit(background_1,(0,0))
    screen.blit(background_1,(1000,0))
    screen.blit(main_text,(325,50))
    screen.blit(start_text, (START_Button))
    screen.blit(out_text,(OUT_Button))


    mouse = pygame.mouse.get_pos()
    if START_Button.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
        start_running = False
        running = True

    pygame.display.update()


    if OUT_Button.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
            pygame.quit()
            start_running = False
            running=False
    else:
        for event in pygame.event.get():    
            if event.type == pygame.QUIT:
                pygame.quit()
                running=False

    


#MAIN_GAME
while running:

    
    screen.blit(background_1,(background_2,0))
    screen.blit(background_1,(background_2 + 600,0))
    screen.blit(background_1,(background_2 - 600,0))
    screen.blit(wood,(wood_x,wood_y))
    screen.blit(castle,(castle_x,castle_y))
    screen.blit(door, (door_x,door_y))




    #Touch_Objects
    player_obj = player_walk_left[0].get_rect (topleft = (player_x,player_y) )

    #ORCS
    if orc_list:
        for el in orc_list:
           screen.blit(orc_1, el)
           if keys[pygame.K_LEFT]:
               el.x += 2
           elif keys[pygame.K_RIGHT]:
               el.x -= 2
               if keys[pygame.K_RIGHT] and player_x > 580:
                    el.x -=2
               if keys[pygame.K_RIGHT] and player_x >600:
                    el.x -=2
           #DEAD
           if player_obj.colliderect(el):
                DEAD = True
    #GHOSTS
    if ghost_list:
        for el in ghost_list:
            screen.blit(ghost,(el))
            if ghost_list:
                el.x -= 4
                if keys[pygame.K_RIGHT] and player_x > 580:
                    el.x -=4
                if keys[pygame.K_RIGHT] and player_x > 600:
                    el.x -=4
        if player_obj.colliderect(el):
            DEAD = True
        

    #Keyboard
    keys = pygame.key.get_pressed()

    #Objects

    if keys[pygame.K_LEFT]:
        wood_x +=2
    if keys[pygame.K_RIGHT]:
        wood_x -=2

    #CASTLE
    if keys[pygame.K_RIGHT]:
        castle_x -=2
    if keys[pygame.K_RIGHT] and player_x > 580:
            castle_x -=2
    if keys[pygame.K_LEFT]:
        castle_x +=2
    #Door
    if keys[pygame.K_RIGHT]:
        door_x -=2
    if keys[pygame.K_RIGHT] and player_x > 580:
            door_x -=2
    if keys[pygame.K_LEFT]:
        door_x +=2

    door_rect = door.get_rect(topleft=(door_x, door_y))






    #Bewegungen-Player nach links/rechts
    if keys[pygame.K_LEFT]:
        background_2 +=2
        screen.blit(player_walk_left[player_walk],(player_x,player_y))  
    elif keys[pygame.K_RIGHT]:
        background_2 -=2
        screen.blit(player_walk_right[player_walk],(player_x,player_y))
    else: screen.blit(player_walk_right[0],(player_x,player_y))


    if keys[pygame.K_LEFT] and player_x > 40:
        player_x -= player_speed

    elif keys[pygame.K_RIGHT] and player_x < 600:
        player_x += player_speed

    
    #Jump
    if not is_jump:
        if keys[pygame.K_UP]:
            is_jump = True
    else:
        if jump_cound >= -10:
            if jump_cound>0:
                player_y -= (jump_cound **2)/2
            else:
                player_y += (jump_cound **2)/2
            jump_cound -=1
        else:
            is_jump = False
            jump_cound = 10

    #Sword
    if sword_right_list:
        for (i_sword,el_sword) in enumerate(sword_right_list):
            screen.blit(sword_right,(el_sword.x,el_sword.y))
            el_sword.x+=4

            if el_sword.x > 1000:
                sword_right_list.pop(i_sword)

            if ghost_list:
                for (i, el_ghost) in enumerate(sword_right_list):
                    if el.colliderect(el_ghost):
                        ghost_list.pop(i)
                        sword_right_list.pop(i_sword)
            if orc_list:
                for (i,el_orc) in enumerate(sword_right_list):
                    if el.colliderect(el_orc):
                        orc_list.pop(i)
                        sword_right_list.pop(i_sword)


    #Bewegungen-�nderungen des Bilds
    if player_walk == 3:
        player_walk = 0
    else:
        player_walk += 1 

    #Weltgrenze
    if background_2 == -600:
        background_2 = 0
    elif background_2 == 601:
        background_2 = 600

    #Grenze
    if keys[pygame.K_RIGHT] and player_x > 580:
        background_2 -=2




    #DEAD-React
    if DEAD:
        screen.blit(castle_background,(0,0))
        screen.blit(DEAD_text,(325,100))
        screen.blit(RESTART, (RESTART_Button))

        #RESTART
        mouse = pygame.mouse.get_pos()
        if RESTART_Button.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
            DEAD = False
            player_x = 205
            orc_list.clear()
            sword_right_list.clear()
            ghost_list.clear()

    #END
    if END:
        screen.blit(castle_background,(0,0))
        screen.blit(END_text,(300,0))
        screen.blit(level2_text,(level2_Button))

        mouse = pygame.mouse.get_pos()
        if level2_Button.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
            level2 = True
            END = False
            running = False
        

    #Display_Update
    pygame.display.update()
    
    for event in pygame.event.get():    
        if event.type == pygame.QUIT:
            pygame.quit()
            running=False
        if event.type==orc_timer:
            orc_list.append(orc_1.get_rect(topleft = (player_x+500,195)))
        if event.type == ghost_timer:
            ghost_list.append(ghost.get_rect(topleft = (player_x+600,195)))
        if running and event.type == pygame.KEYUP and event.key == pygame.K_f and sword_left > 0:
            sword_right_list.append(sword_right.get_rect(topleft = (player_x+20,player_y+20)))
            sword_left -= 1
        #Door
        if event.type == pygame.KEYUP and event.key == pygame.K_e and player_obj.colliderect(door_rect):
            END = True

    clock.tick(20)

while level2:
    screen.blit(castle_background,(castle_background_x,0))
    keys = pygame.key.get_pressed()

    #Player Bewegungen
    if keys[pygame.K_LEFT]:
        castle_background_x +=2
        screen.blit(player_walk_left[player_walk],(player_x-500,player_y+35))  
    elif keys[pygame.K_RIGHT]:
        castle_background_x -=2
        screen.blit(player_walk_right[player_walk],(player_x-500,player_y+35))
    else: screen.blit(player_walk_right[0],(player_x-500,player_y+35))


    if keys[pygame.K_LEFT] and player_x > 40:
        player_x -= player_speed

    elif keys[pygame.K_RIGHT] and player_x < 1000:
        player_x += player_speed

    #Player_Speed
    if player_walk == 3:
        player_walk = 0
    else:
        player_walk += 1

    #Weltgrenze
    if castle_background_x == -600:
        castle_background_x = 0
    elif castle_background_x == 1201:
        castle_background_x = 1200



    pygame.display.update()

    for event in pygame.event.get():    
        if event.type == pygame.QUIT:
          pygame.quit()
          running=False

    clock.tick(60)



    