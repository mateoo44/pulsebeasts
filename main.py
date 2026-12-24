import pygame, random, math, json, sys

pygame.init()
reloj = pygame.time.Clock

ANCHO, ALTO = 800, 600

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pulsebeasts")
reloj = pygame.time.Clock()


corriendo = True
while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False
            
    
    pantalla.fill((18, 18, 28))
    pygame.display.flip()
    reloj.tick(60)
    
pygame.quit()
sys.exit()
    