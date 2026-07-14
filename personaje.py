import pygame

class Personaje():
    def __init__(self, x, y):
        self.shape=pygame.Rect(0,0,40,40)
        self.shape.center=(x,y)

    def dibujar(self, ventana):
        pygame.draw.rect(ventana, (255,255,0), self.shape)