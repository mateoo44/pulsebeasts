import pygame, random, math, json, sys

pygame.init()
reloj = pygame.time.Clock

ANCHO, ALTO = 800, 600

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pulsebeasts")
reloj = pygame.time.Clock()

TILE = 40
MAPA = [
    "######################################",
    "#....................................#",
    "#...###.....####.....................#",
    "#.................#..................#",
    "#......###........#..................#",
    "#.....#.......#......................#",
    "#.....#.......#......................#",
    "#.................#..................#",
    "#....####.........#..................#",
    "#.................#..................#",
    "#...#.......#########................#",
    "#....................................#",
    "######################################",
]



paredes = []
for fila, linea in enumerate(MAPA):
    for col, tile in enumerate(linea):
        if tile == "#":
            paredes.append((pygame.Rect(col * TILE, fila * TILE, TILE, TILE)))
            
jugador = pygame.Rect(100, 100, 28, 28) 
VEl = 4

cam_x = 0
cam_y = 0

corriendo = True
while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False
    
    print("jugador", jugador.x, jugador.y, "cam", cam_x, cam_y)
    
    teclas = pygame.key.get_pressed()
    dx = 0
    dy = 0
    if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
        dx -= VEl
    if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
        dx += VEl
    if teclas[pygame.K_s] or teclas[pygame.K_DOWN]:
        dy += VEl
    if teclas[pygame.K_w] or teclas[pygame.K_UP]:
        dy -= VEl
        
    cam_x = jugador.centerx - ANCHO // 2
    cam_y = jugador.centery - ALTO // 2
    
    ANCHO_MAPA = len(MAPA[0]) * TILE
    ALTO_MAPA = len(MAPA) * TILE
    cam_x = max(0, min(cam_x, ANCHO_MAPA - ANCHO))
    cam_y = max(0, min(cam_y, ALTO_MAPA - ALTO))
    

    
            
    jugador.x += dx
    for pared in paredes:
        if jugador.colliderect(pared):
            jugador.x -= dx
            break
        
    jugador.y += dy
    for pared in paredes:
        if jugador.colliderect(pared):
            jugador.y -= dy
            break    
    
    pantalla.fill((18, 18, 28))
    for fila, linea in enumerate(MAPA):
        for col, tile in enumerate(linea):
            x = col * TILE - cam_x
            y = fila * TILE -cam_y
            if x < -TILE or x > ANCHO or y < -TILE or y > ALTO:
                continue
            if tile == "#":
                pygame.draw.rect(pantalla, (60, 60, 95), (x, y, TILE, TILE))
            else:
                pygame.draw.rect(pantalla, (25, 25, 40), (x, y, TILE, TILE))

                
    pygame.draw.rect(pantalla, (100, 220, 255), (jugador.x - cam_x, jugador.y - cam_y, jugador.width, jugador.height))
    
    pygame.display.flip()
    reloj.tick(60)
    
pygame.quit()
sys.exit()
    
    
