import pygame
import constantes as const
from personaje import Personaje
pygame.init()

jugador=Personaje(50, 50)
ventana=pygame.display.set_mode((const.WIDTH, const.HEIGHT))

pygame.display.set_caption("Campfire")
run=True

while run:

    jugador.dibujar(ventana)

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_a:
                print("izquierda")
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_w:
                print("arriba")

        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_d:
                print("derecha")

        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_s:
                print("abajo")
    pygame.display.update()

pygame.quit() 