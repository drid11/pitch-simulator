import pygame
#=================================
# bienvenue dans le code de pitch simulator le joyeux royaume du bordel lmao
# il se peut que tout ne soit pas commenté car j'ai pas eu le temps
# ce projet m'a permis d'apprendre pygame au passage (merci aux tutos)
#avant toute chose ceci est la seule version sans bug du programme donc ça n'affiche qu'une fenetre
#=================================
pygame.init()

#variables qu'on m'a dit de mettre dans le tuto (j'ai suivi comme un mouton)
screen = pygame.display.set_mode([500,500])
pygame.display.set_caption("pitch simulator")
background = (39,39,87)
framerate= 60
font = pygame.font.Font("freesansbold.ttf",16)
timer = pygame.time.Clock()

total=1
def draw_task():

    image = pygame.image.load("pitch.png").convert()
    screen.blit(image, (150, 200))
    hitbox = (150,200,210,113)
    pitch = pygame.draw.rect(screen,(39,39,87),hitbox,1)
    souris = pygame.mouse.get_pos()
    total = 1
    return pitch




run = True
# boucle principale
while run :
    timer.tick(framerate)
    for event in pygame.event.get():
        if event.type == pygame.QUIT :
            run = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and task.collidepoint(event.pos): #bah on detecte le click sur le bouton

                total += 1
                print(total)



    screen.fill(background)
    green=(0, 255, 0)
    task=draw_task()
    pygame.display.flip()


pygame.quit()
# oui j'ai bridé le jeu a 60fps
