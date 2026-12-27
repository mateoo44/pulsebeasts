import pygame, random, math, json, sys
import pytmx

pygame.init()
reloj = pygame.time.Clock
jugador = pygame.Rect(100, 100, 50, 50)
#colore
blanco = (255, 255, 255)
fuente = pygame.font.SysFont("arial", 32)

ANCHO, ALTO = 800, 600

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pulsebeasts")
reloj = pygame.time.Clock()

tmx_data = pytmx.load_pygame("mapa.tmx")

oro = 50
tiene_nucleo = False
portal_activo = False 

dialogo_texto = ""
dialogo_tiempo = 0.0

pos_guia = None
pos_vendedor = None
pos_portal = None



paredes = []
for layer in tmx_data.visible_layers:
    if isinstance(layer, pytmx.TiledTileLayer) and layer.name == "paredes":
        for x, y, gid in layer:
            if gid != 0:
                paredes.append(pygame.Rect(x * tmx_data.tilewidth,
                                           y * tmx_data.tileheight,
                                           tmx_data.tilewidth,
                                           tmx_data.tileheight))
                

spawn_jugador = None
objetos_mapa = []
for obj in tmx_data.objects:
    if obj.name == "spawn":
        spawn_jugador = (obj.x, obj.y)
    elif obj.name == "NPCGuia":
        pos_guia = pygame.Rect(obj.x, obj.y, 40, 40)
    elif obj.name == "npcvendedor":
        pos_vendedor = pygame.Rect(obj.x, obj.y, 40, 40)
    elif obj.name == "PortalMazmorra":
        pos_portal == pygame.Rect(obj.x, obj.y, 40, 40)
    objetos_mapa.append(obj)
if spawn_jugador:
    jugador.x , jugador.y = spawn_jugador


TILE = 40
MAPA = [
    "######################################",
    "#....................................#",
    "#...........####.....................#",
    "#....................................#",
    "#.....#..............................#",
    "#.....#..............................#",
    "#.....#.......#......................#",
    "#.................#..................#",
    "#....####.........#..................#",
    "#.................#..................#",
    "#...#.......#########................#",
    "#....................................#",
    "#................####................#",
    "#................######..............#",
    "#....................................#",
    "#..........###.......................#",
    "#...###..............###.............#",
    "#...........####.....................#",
    "######################################",
]




            

VEl = 4

ataque_cooldown = 0.0
ataque_radio = 65
ataque_danio = 10
ataque_duracion_visual = 0.0

cam_x = 0
cam_y = 0

enemigos = [
    {"x": 400, "y": 300, "vel": 2, "hp": 30, "nombre": "Slime", "dir": 1, "cooldown": 0.0, "x_min": 300, "x_max": 500, "hp_max": 30, "rect":pygame.Rect(400 - 14, 300 - 14, 28, 28)},
    {"x": 600, "y": 200, "vel": 2.5, "hp": 20, "nombre": "Bicho", "dir": -1, "cooldown": 0.0, "x_min": 500, "x_max": 700, "hp_max": 20, "rect":pygame.Rect(400 - 14, 300 - 14, 28, 28)},
]
jugador_hp = 100
jugador_hp_max = 100

#sprites/dibujitos
abajo = pygame.image.load("abajo.png")
abajo.set_colorkey((blanco))
abajo = abajo.convert_alpha()

arriba = pygame.image.load("arriba.png")
arriba.set_colorkey((blanco))
arriba = arriba.convert_alpha()

derecha = pygame.image.load("perfil_derecho.png")
derecha.set_colorkey((blanco))
derecha = derecha.convert_alpha()

izquierda = pygame.image.load("pefil_izquierdo.png")
izquierda.set_colorkey((blanco))
izquierda = izquierda.convert_alpha()

atq_izquierda_abajo = pygame.image.load("ataque_abajo.png")
atq_izquierda_abajo.set_colorkey((blanco))
atq_izquierda_abajo = atq_izquierda_abajo.convert_alpha()

atq_espalda = pygame.image.load("atq_espalda.png")
atq_espalda.set_colorkey((blanco))
atq_espalda = atq_espalda.convert_alpha()

atq_izquierda = pygame.image.load("atq_izquierda.png")
atq_izquierda.set_colorkey((blanco))
atq_izquierda = atq_izquierda.convert_alpha()

atq_derecha = pygame.image.load("atq_derecho.png")
atq_derecha.set_colorkey((blanco))
atq_derecha = atq_derecha.convert_alpha()

#tamaño ajustadoxd
TAM = (jugador.width + 20, jugador.height + 20)
abajo = pygame.transform.scale(abajo, TAM)
arriba = pygame.transform.scale(arriba, TAM)
atq_izquierda_abajo = pygame.transform.scale(atq_izquierda_abajo, TAM)
atq_derecha = pygame.transform.scale(atq_derecha, TAM)
atq_espalda = pygame.transform.scale(atq_espalda, TAM)
atq_izquierda = pygame.transform.scale(atq_izquierda, TAM)
derecha = pygame.transform.scale(derecha, TAM)
izquierda = pygame.transform.scale(izquierda, TAM)


ataque_direccion = "abajo"
direccion = "abajo"
for obj in tmx_data.objects:
    if obj.name == "casa":
        paredes.append(pygame.Rect(obj.x, obj.y, obj.width, obj.height))  


corriendo = True
while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_e:
            if pos_guia and jugador.colliderect(pos_guia.inflate(60, 60)):
                dialogo_texto = "anciano: necesitas un nucleo  de pulso (50 de oro) para activar  el portal"
                dialogo_tiempo = 4.0
            
            elif pos_vendedor and jugador.colliderect(pos_vendedor.inflate(60, 60)):
                if tiene_nucleo:
                    dialogo_texto = "vendedor: ya tenes el nucleo. anda al portal!"
                    dialogo_tiempo = 3.0
                elif oro >= 50:
                    oro  -=  50
                    tiene_nucleo = True
                    dialogo_texto = "vendedor: compraste el pulso! (-50 oro)"
                    dialogo_tiempo = 3.0
                else:
                    dialogo_texto = f"vendedor: te falta oro ({oro}/50), mata enemigospara juntar"
                    dialogo_tiempo = 3.0
                    
            elif pos_portal and jugador.colliderect(pos_portal.inflate(40, 40)):
                if not portal_activo:
                    if tiene_nucleo:
                        portal_activo = True
                        tiene_nucleo = False
                        dialogo_texto = "portal activado! ahora podes entrar a la mazmorra"
                        dialogo_tiempo = 3.0
                    else: 
                        dialogo_texto = "el portal esta inactivo. necesita un nucleo de pulso"
                        dialogo_tiempo = 3.0
                        
                else:
                    print("entrando ala mazmorra....")
            
        
   
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
            if ataque_cooldown <= 0:
                ataque_cooldown = 0.35
                ataque_duracion_visual = 0.12
                ataque_direccion = direccion
                for e in enemigos:
                    dx_e = e["x"] - jugador.centerx
                    dy_e = e["y"] - jugador.centery
                    distancia = math.hypot(dx_e, dy_e)
                    
                    if distancia <= ataque_radio:
                        en_direccion = False
                        if ataque_direccion == "derecha" and  dx_e > 0:
                            en_direccion = True
                        if ataque_direccion == "izquierda" and dx_e < 0:
                            en_direccion = True
                        if ataque_direccion == "abajo" and dy_e > 0:
                            en_direccion = True
                        if ataque_direccion == "arriba" and dy_e < 0:
                            en_direccion = True
                            
                        if en_direccion:
                            e["hp"] -= ataque_danio
    
                
                enemigos[:] = [e for e in enemigos if e["hp"] > 0]
    dt = reloj.tick(60) / 1000  
    if ataque_cooldown > 0:
        ataque_cooldown -= dt
    if ataque_duracion_visual > 0:
        ataque_duracion_visual -= dt
    if dialogo_tiempo > 0:
        dialogo_tiempo -= dt
                    
        
    
    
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
    
    if dx > 0:
        direccion = "derecha"
    elif dx < 0:
        direccion = "izquierda"
    if dy > 0:
        direccion = "abajo"
    elif dy < 0:
        direccion = "arriba"
    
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
      
    
    for e in enemigos:   
       dx = jugador.centerx - e["x"]
       dy = jugador.centery - e["y"]
       distancia = math.hypot(dx, dy)
       
       v_x = e["x"]
       v_y = e["y"]
       
       if e["cooldown"] > 0:
           e["cooldown"] -= dt
        
     
       
       if distancia > 200:
           e["x_min"] = e["x"] - 100
           e["x_max"] = e["x"] + 100
           e["x"] += e["vel"] * e["dir"]
           if e["x"] <= e["x_min"]:
               e["dir"] = 1
           elif e["x"]  >= e["x_max"]:
               e["dir"] = -1
       else:
            if distancia > 20:
                e["x"] += (dx / distancia) * e["vel"]
                e["y"] += (dy / distancia) * e["vel"]   
            if distancia  < 40 and e["cooldown"] <= 0:
                jugador_hp -= 10
                e["cooldown"] = 1.0 

                
       

       e["rect"].x = e["x"] - 14
       
       for pared in paredes:
            if e["rect"].colliderect(pared):
                e["x"] = v_x
                e["rect"].x = v_x - 14
                if distancia > 200:
                    e["dir"] = -e["dir"]
                break
           
       e["rect"].y = e["y"] - 14
       for pared in paredes:
            if e["rect"].colliderect(pared):
              e["y"] = v_y
              e["rect"].y = v_y - 14
            break
                  
       
       
       
       
                    

        
                
        
    
         
        
    cam_x = jugador.centerx - ANCHO // 2
    cam_y = jugador.centery - ALTO // 2
    
    ANCHO_MAPA = tmx_data.width * tmx_data.tilewidth
    ALTO_MAPA = tmx_data.height * tmx_data.tileheight
    cam_x = max(0, min(cam_x, ANCHO_MAPA - ANCHO))
    cam_y = max(0, min(cam_y, ALTO_MAPA - ALTO))
    

    
            
    
    
    pantalla.fill((18, 18, 28))
    #for fila, linea in enumerate(MAPA):
     #   for col, tile in enumerate(linea):
      #      x = col * TILE - cam_x
       #     y = fila * TILE -cam_y
        #    if x < -TILE or x > ANCHO or y < -TILE or y > ALTO:
         #       continue
          #  if tile == "#":
           #     pygame.draw.rect(pantalla, (60, 60, 95), (x, y, TILE, TILE))
            #else:
             #   pygame.draw.rect(pantalla, (25, 25, 40), (x, y, TILE, TILE))
             
    for layer in tmx_data.visible_layers:
        if isinstance(layer, pytmx.TiledTileLayer):
            for x, y, gid in layer:
                tile = tmx_data.get_tile_image_by_gid(gid)
                if tile:
                    pantalla.blit(tile, (x * tmx_data.tilewidth - cam_x,
                                         y * tmx_data.tileheight - cam_y))
                    
    for obj in tmx_data.objects:
        if obj.image:
            ancho_obj = int(obj.width)
            alto_obj = int(obj.height)
            
            if ancho_obj > 0 and alto_obj > 0:
                imagen_escalada = pygame.transform.scale(obj.image, (ancho_obj, alto_obj))
                pantalla.blit(imagen_escalada, (obj.x - cam_x, obj.y - cam_y))
            else:
                pantalla.blit(obj.image, (obj.x - cam_x, obj.y - cam_y))

    
    for e in enemigos:
        ex = e["x"] - cam_x
        ey = e["y"] - cam_y  
        pygame.draw.circle(pantalla, (255, 70, 85), (ex, ey), 14) 
        pygame.draw.rect(pantalla, (200, 40, 40), (ex - 15, ey - 22, 30, 4))
        pygame.draw.rect(pantalla, (50, 200, 100), (ex - 15, ey - 22, 33 * (e["hp"] / e["hp_max"]), 4))           
    
    if ataque_duracion_visual > 0:
        if direccion == "abajo":
            sprite_actual = atq_izquierda_abajo
        elif direccion == "arriba":
            sprite_actual = atq_espalda
        elif direccion == "derecha":
            sprite_actual = atq_derecha
        else:
            sprite_actual = atq_izquierda
    else:
        if direccion == "abajo":
            sprite_actual = abajo
        elif direccion == "arriba":
            sprite_actual = arriba
        elif direccion == "derecha":
            sprite_actual = derecha
        else:
            sprite_actual = izquierda 
        
    pantalla.blit(sprite_actual, (jugador.x - cam_x - 6, jugador.y - cam_y - 6))
            
    #jugador
    pygame.draw.rect(pantalla, (200, 40, 40), ( 20, 20, 200, 20))
    pygame.draw.rect(pantalla, (50, 200, 100), (20, 20, 200 * (jugador_hp / jugador_hp_max), 20))
    
    if dialogo_tiempo > 0 and dialogo_texto:
        texto_dlg = fuente.render(dialogo_texto, True, blanco)
        rect_dlg = texto_dlg.get_rect(center=(ANCHO // 2, ALTO - 40))
        pygame.draw.rect(pantalla, (30, 32, 48), rect_dlg.inflate(20, 10),  border_radius=8)
        pygame.draw.rect(pantalla, ( 100, 220, 255), rect_dlg.inflate(20, 10), 2, border_radius=8)
        pantalla.blit(texto_dlg, rect_dlg)
        
    texto_oro = fuente.render(f"oro: {oro}", True, (255, 215, 0))
    pantalla.blit(texto_oro, (650, 20))
    if tiene_nucleo:
        texto_nuc = fuente.render("nucleo: SI", True, (100, 220, 255))
        pantalla.blit(texto_nuc, (650, 55))
    
    if pos_guia and jugador.colliderect(pos_guia.inflate(60, 60)):
        texto_e = fuente.render("E: habla", True, blanco)
        pantalla.blit(texto_e, (pos_guia.x - cam_x, pos_guia.y - cam_y -25))
    
    
    
    
    if ataque_duracion_visual > 0:
        
        cx = jugador.centerx - cam_x
        cy = jugador.centery - cam_y
        radio = ataque_radio
        rect_arco = pygame.Rect(cx - radio, cy - radio, radio * 2, radio * 2)
        
        if ataque_direccion == "arriba":
            ang_ini, ang_fin = math.radians(20), math.radians(160)
        elif ataque_direccion == "abajo":
            ang_ini, ang_fin = math.radians(200), math.radians(340)
        elif ataque_direccion == "derecha":
            ang_ini, ang_fin = math.radians(-70), math.radians(70)
        else:
            ang_ini, ang_fin = math.radians(110), math.radians(250) 
        pygame.draw.arc(pantalla, (200, 240, 255), rect_arco, ang_ini, ang_fin, 5)   
            
    pygame.display.flip()
    
pygame.quit()
sys.exit()
    
    
