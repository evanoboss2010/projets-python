import pygame
import random

pygame.init()

font = pygame.font.SysFont(None, 50)

fenetre = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mon premier jeu !")

ennemi_x = random.randint(0, 750)
ennemi_y = random.randint(0, 550)
ennemi_vivant = True

joueur_x = 400
joueur_y = 300
vitesse = 0.2

score = 0


temps_debut = pygame.time.get_ticks()
duree = 20000



running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    touches = pygame.key.get_pressed()
    if touches[pygame.K_LEFT]:
        joueur_x -= vitesse
    if touches[pygame.K_RIGHT]:
        joueur_x += vitesse
    if touches[pygame.K_UP]:
        joueur_y -= vitesse
    if touches[pygame.K_DOWN]:
        joueur_y += vitesse

    if ennemi_vivant and joueur_x < ennemi_x + 50 and joueur_x + 50 > ennemi_x and joueur_y < ennemi_y + 50 and joueur_y + 50 > ennemi_y:
        ennemi_x = random.randint(0, 750)
        ennemi_y = random.randint(0, 550)
        score += 1
        vitesse += 0.01

    temps_ecoule = pygame.time.get_ticks() - temps_debut
    temps_restant = (duree - temps_ecoule) // 1000 


    if temps_ecoule >= duree:
        running = False
 
    



    
    fenetre.fill((0, 0, 0))
    pygame.draw.rect(fenetre, (0, 0, 255), (joueur_x, joueur_y, 50, 50))
    pygame.draw.rect(fenetre, (255, 0, 0), (ennemi_x, ennemi_y, 30, 35))

    texte_temps = font.render("Temps : " + str(temps_restant), True, (255, 255, 255))
    fenetre.blit(texte_temps, (300, 10))

    texte_score = font.render("Score : " + str(score), True, (255, 255, 255))
    fenetre.blit(texte_score, (10, 10))

    pygame.display.flip()

fenetre.fill((0, 0, 0))
texte_fin = font.render("Game Over ! Score : " + str(score), True, (255, 255, 255))
fenetre.blit(texte_fin, (200, 280))
pygame.display.flip()
pygame.time.wait(3000) 

pygame.quit()