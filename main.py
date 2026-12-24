import pygame, random, math, json, sys

pygame.init()
reloj = pygame.time.Clock

ANCHO, ALTO = 800, 600

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pulsebeasts")
reloj = pygame.time.Clock()

TILE = 40
MAPA = [
    "#########################",
    "#.......................#",
    "#..####.....####........#",
    "#..#..............#.....#",
    "#..#...###........#.....#",
    "#.....#.......#.........#",
    "#.....#.......#.........#",
    "#.................#.....#",
    "#....####.........#.....#",
    "#.................#.....#",
    "#...#.......#########...#",
    "#.......................#",
    "#########################",
]

corriendo = True
while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False
            
    
    pantalla.fill((18, 18, 28))
    for fila, linea in enumerate(MAPA):
        for col, tile in enumerate(linea):
            x = col * TILE
            y = fila * TILE
            if tile == "#":
                pygame.draw.rect(pantalla,(60, 60, 95), (x, y, TILE, TILE))
            else:
                pygame.draw.rect(pantalla, (25, 25, 40), (x, y, TILE, TILE))
    
    pygame.display.flip()
    reloj.tick(60)
    
pygame.quit()
sys.exit()
    
    
