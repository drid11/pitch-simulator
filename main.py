import pygame
# bienvenue dans le code de pitch simulator le joyeux royaume du bordel lmao
# il se peut que tout ne soit pas commenté car j'ai pas eu le temps
# ce projet m'a permis d'apprendre pygame au passage (merci aux tutos)
pygame.init()


screen = pygame.display.set_mode([500,500])
pygame.display.set_caption("pitch simulator")
background = (39,39,87)
framerate= 60
font = pygame.font.Font("freesansbold.ttf",16)
timer = pygame.time.Clock()

def draw_task():
    pass

run = True
while run :
    timer.tick(framerate)
    for event in pygame.event.get():
        if event.type == pygame.QUIT :
            run = False
    screen.fill(background)
    pygame.display.flip()

pygame.quit()