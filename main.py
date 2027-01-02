import pygame, random, math, json, sys
import pytmx
from clases import Enemigo, Personaje, Escenario


pygame.init()
reloj = pygame.time.Clock
jugador = Personaje(100, 100)

#colore
blanco = (255, 255, 255)

#fuentes para escribir
fuente = pygame.font.SysFont("arial", 32)
fuente_titulo = pygame.font.SysFont("arial", 64)
fuente_chica = pygame.font.SysFont("arial", 16)

#ventana
ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pulsebeasts")
reloj = pygame.time.Clock()


#cargar mapa
mapa = Escenario("mapa.tmx")
paredes = mapa.paredes
if mapa.spawn:
    jugador.rect.x, jugador.rect.y, = mapa.spawn
    jugador.x, jugador.y = mapa.spawn


#hotbar
hotbar = [
    {"nombre": "Espada", "tipo": "espada", "cantidad": 1},
    None,
    None,
    None,
    None,   
]


#tienda
TIENDA_ITEMS = [
    {
        "nombre": "Pocion de Vida",
        "precio": 30,
        "descripcion": "Cura 50 de vida",
        "efecto": "curar",
        "valor": 50,
    },
    {
        "nombre": "Amplificador de espada",
        "precio": 50,
        "descripcion": "Cura 50 de vida",
        "efecto": "ampliar_radio",
        "valor": 40,
    },
    {
        "nombre": "SuperMejora",
        "precio": 1000,
        "descripcion": "da un superpoder magico...",
        "efecto": "sentry",
        "valor": 0,  
    },
]
#funcion de la tienda y hotbar
def aplicar_efecto(item, jugador):
    if item["efecto"] == "curar":
        jugador.hp = min(jugador.hp_max, jugador.hp + item["valor"])
    elif item["efecto"] == "ampliar_radio":
        global ataque_radio
        ataque_radio += item["valor"]
    elif item["efecto"] == "sentry":
        global sentry
        sentry = True
        
        
def agregar_al_hotbar(item):
    for i in range(1, 5):
        if hotbar[i] and hotbar[i]["nombre"] == item["nombre"]:
            hotbar[i]["cantidad"] += 1
            return True
    for i in range(1, 5):
        if hotbar[i] is None:
            hotbar[i] = {"nombre": item["nombre"], "tipo": item["efecto"], "cantidad": 1, "valor": item["valor"]}
            return True
    return False
    




#variables
TILE = 40

VEl = 4

ataque_cooldown = 0.0
ataque_radio = 80
ataque_danio = 10
ataque_duracion_visual = 0.0
ataque_direccion = jugador.direccion

cam_x = 0
cam_y = 0

estado = "PUEBLO"

oro = 5000
xp = 0
nivel = 1
tiene_nucleo = False
portal_activo = False 

dialogo_texto = ""
dialogo_tiempo = 0.0

pos_guia = None
pos_vendedor = None
pos_portal = None

indice_tiendas = 0
sentry = False
sentry_cooldown = 0.0
sentry_activo_tiempo = 0.0
sentry_resaca_tiempo = 0.0

slot_seleccionado = 0


#cargar npcs   
for obj in mapa.objetos:
    if obj.name == "NPCGuia":
        pos_guia = pygame.Rect(obj.x, obj.y, 70, 70)
    elif obj.name == "npcvendedor":
        pos_vendedor = pygame.Rect(obj.x, obj.y, 70, 70)
    elif obj.name == "PortalMazmorra":
        pos_portal = pygame.Rect(obj.x, obj.y, 70, 70)
    elif obj.name == "casa":
        paredes.append(pygame.Rect(obj.x, obj.y, obj.width, obj.height))
 

#enemigos
enemigos = [Enemigo(400, 300, 400, 300, 2, 30), Enemigo(600, 200, 600, 200, 2.5, 20)]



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

superheroe = pygame.image.load("superheroe.jpeg")
superheroe.set_colorkey((0, 0, 0))
superheroe = superheroe.convert_alpha()

pocion_curar = pygame.image.load("pocion_cura.jpeg")
pocion_curar.set_colorkey((0, 0, 0))
pocion_curar = pocion_curar.convert_alpha()

#tamaño ajustadoxd
TAM = (jugador.rect.width + 20, jugador.rect.height + 20)
abajo = pygame.transform.scale(abajo, TAM)
arriba = pygame.transform.scale(arriba, TAM)
atq_izquierda_abajo = pygame.transform.scale(atq_izquierda_abajo, TAM)
atq_derecha = pygame.transform.scale(atq_derecha, TAM)
atq_espalda = pygame.transform.scale(atq_espalda, TAM)
atq_izquierda = pygame.transform.scale(atq_izquierda, TAM)
derecha = pygame.transform.scale(derecha, TAM)
izquierda = pygame.transform.scale(izquierda, TAM)
superheroe = pygame.transform.scale(superheroe, TAM)

ataque_direccion = "abajo"
direccion = "abajo"
 


corriendo = True
while corriendo:
    if estado == "GAMEOVER":
            for evento in pygame.event.get():
                    if evento.type == pygame.QUIT:
                        corriendo = False
                    if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                        estado = "PUEBLO"
                        jugador.hp = jugador.hp_max
                        if mapa.spawn:
                            jugador.rect.x, jugador.rect.y = mapa.spawn 
                            jugador.x, jugador.y = mapa.spawn
                        enemigos = [Enemigo(400, 300, 2, 30), Enemigo(600, 200, 2.5, 20)]
            pantalla.fill((10, 10, 15))
            titulo = fuente_titulo.render("¡MORISTE!", True, (255, 70, 85))
            pantalla.blit(titulo, titulo.get_rect(center=(ANCHO // 2, 250)))
            subtitulo = fuente.render("presiona ENTER para continuar", True, blanco)
            pantalla.blit(subtitulo, subtitulo.get_rect(center=(ANCHO // 2, 350)))
            pygame.display.flip()
            reloj.tick(60)
            continue
        
    if estado == "TIENDA":
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                corriendo = False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_DOWN:
                    indice_tiendas = (indice_tiendas + 1) % len(TIENDA_ITEMS)
                elif evento.key == pygame.K_UP:
                    indice_tiendas = (indice_tiendas - 1) % len(TIENDA_ITEMS)
                elif evento.key == pygame.K_RETURN:
                    item = TIENDA_ITEMS[indice_tiendas]
                    if oro >= item["precio"]:
                        if item["efecto"] == "curar":
                            if agregar_al_hotbar(item):
                                oro -= item["precio"]
                                dialogo_texto = f"compraste {item['nombre']}"
                                dialogo_tiempo = 2.0
                            else:
                               dialogo_texto = "hotbar lleno"
                        else:
                            oro -= item["precio"]
                            aplicar_efecto(item, jugador)
                        dialogo_tiempo = 2.0
                    else:
                        dialogo_texto = "Oro insuficiente"
                        dialogo_tiempo = 2.0
                        
                
                elif evento.key == pygame.K_ESCAPE:
                    estado = "PUEBLO"
                    
                    
        pantalla.fill((18, 18, 28))
        
        panel = pygame.Rect(100, 70, 600, 460)
        pygame.draw.rect(pantalla, (30, 32, 48), panel, border_radius=12)
        pygame.draw.rect(pantalla, (100, 220, 255), panel, 2, border_radius=12)
        
        titulo = fuente_titulo.render("TIENDA", True, blanco)
        pantalla.blit(titulo, titulo.get_rect(center=(ANCHO // 2, 100)))
        
        for i, item in enumerate(TIENDA_ITEMS):
            y = 160 + i * 90
            fila = pygame.Rect(130, y, 540, 75)
            if i == indice_tiendas:
                pygame.draw.rect(pantalla, (60, 80, 120), fila, border_radius=8)
                pygame.draw.rect(pantalla, blanco, fila, 2, border_radius=8)
            else:
                pygame.draw.rect(pantalla, (45, 48, 65),  fila, border_radius=8)
                
                
            nombre = fuente.render(item["nombre"], True, blanco)
            pantalla.blit(nombre, (150, y +8))
            
            precio_txt = fuente.render(f"{item['precio']} oro", True, (255, 215, 0))
            pantalla.blit(precio_txt, (560, y + 8))
            
            desc = fuente.render(item["descripcion"], True, (150, 150, 180))
            pantalla.blit(desc, (150, y + 42))
            
        oro_txt = fuente.render(f"oro{oro}", True, blanco)
        pantalla.blit(oro_txt, (620, 20))
        
        inst = fuente.render("arriba/abajo elegir   ENTER comprar   ESC salir", True, ( 150, 150, 180))
        pantalla.blit(inst, inst.get_rect(center=(ANCHO // 2, 555)))
        
        if dialogo_tiempo > 0 and dialogo_texto:
            texto_dlg = fuente.render(dialogo_texto, True, blanco)
            rect_dlg = texto_dlg.get_rect(center=(ANCHO // 2, ALTO - 25))
            pantalla.blit(texto_dlg, rect_dlg)
            
        pygame.display.flip()
        reloj.tick(60)
        continue
    
    
            

        

        
                         
                    
                    
    #for evento pueblo          
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False    
        #dialogos de npc
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_e:
            if pos_guia and jugador.rect.colliderect(pos_guia.inflate(60, 60)):
                dialogo_texto = "anciano: necesitas un nucleo \n de pulso (50 de oro) para \n activar  el portal"
                dialogo_tiempo = 4.0
                
            
            elif pos_vendedor and jugador.rect.colliderect(pos_vendedor.inflate(60, 60)):
                estado = "TIENDA"
                indice_tiendas = 0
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
                    
            elif pos_portal and jugador.rect.colliderect(pos_portal.inflate(40, 40)):
                if not portal_activo:
                    if tiene_nucleo:
                        portal_activo = True
                        tiene_nucleo = False
                        dialogo_texto = "portal activado! ahora podes \n entrar a la mazmorra"
                        dialogo_tiempo = 3.0
                    else: 
                        dialogo_texto = "portal esta inactivo, \n necesitas un nucleo de pulso"
                        dialogo_tiempo = 3.0
                        
                else:
                    print("entrando ala mazmorra....")
            
        
            
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
            if ataque_cooldown <= 0:
                ataque_cooldown = 0.35
                ataque_duracion_visual = 0.12
                ataque_direccion = jugador.direccion
                for e in enemigos:
                    if e.hp <= 0:
                                oro += 5
                                dialogo_texto = "+5 de oro"
                                dialogo_tiempo = 2.0
                    dx_e = e.x - jugador.rect.centerx
                    dy_e = e.y - jugador.rect.centery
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
                            e.hp -= ataque_danio
                    if e.hp <= 0:
                            oro += 5
                            xp += 15
                            dialogo_texto = "+5 de oro"
                            dialogo_tiempo = 2.0
                    enemigos[:] = [e for e in enemigos if e.hp > 0]
                
                
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_q:
            if sentry and sentry_cooldown <= 0 and sentry_activo_tiempo <= 0:
                sentry_cooldodwn = 20
                sentry_activo_tiempo = 5.0
                dialogo_texto = "!El vacio se despierta¡"
                dialogo_tiempo = 2.0
                
                
        if evento.type == pygame.MOUSEWHEEL:
            slot_seleccionado = (slot_seleccionado - evento.y) % 5
        
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_1:
                slot_seleccionado = 0
            elif evento.key == pygame.K_2:
                slot_seleccionado = 1
            elif evento.key == pygame.K_3:
                slot_seleccionado = 2
            elif evento.key == pygame.K_4:
                slot_seleccionado = 3
            elif evento.key == pygame.K_5:
                slot_seleccionado = 4
            elif evento.key == pygame.K_f:
                slot = hotbar[slot_seleccionado]
                if slot and slot["tipo"] != "espada":
                    if slot["tipo"] == "curar":
                        jugador.hp = min(jugador.hp_max, jugador.hp + slot["valor"])
                        slot["cantidad"] -= 1
                        dialogos_texto = "usaste una pocion (+ 50 HP)" 
                        dialogo_tiempo = 1.5
                        if slot["cantidad"] <= 0:
                            hotbar[slot_seleccionado] = None
                                  
                    
    
               
                
    dt = reloj.tick(60) / 1000  
    if ataque_cooldown > 0:
        ataque_cooldown -= dt
    if ataque_duracion_visual > 0:
        ataque_duracion_visual -= dt
    if dialogo_tiempo > 0:
        dialogo_tiempo -= dt
    if sentry_cooldown > 0:
        sentry_cooldown -= dt
                    
        
    paredes = mapa.paredes
    
    teclas = pygame.key.get_pressed()
    jugador.mover(teclas, paredes)  
      
    
    
                  
    for e in enemigos:
       e.actualizar(jugador, paredes, dt)
    
    if sentry_activo_tiempo > 0:
        sentry_activo_tiempo -= dt
        for e in enemigos:
            dx_e = e.x - jugador.rect.centerx
            dy_e = e.y - jugador.rect.centery
            if math.hypot(dx_e, dy_e) <=  250:
                e.hp -= 100
            if e.hp <= 0:
                oro += 5
                xp += 15
                dialogo_texto = "+5 de oro"
                dialogo_tiempo = 2.0    
        enemigos[:] = [e for e in enemigos if e.hp > 0]
        
        if sentry_activo_tiempo <= 0:
            sentry_resaca_tiempo = 10.0
            sprite_actual = abajo
            jugador.hp  = min(jugador.hp, 30)
            jugador.vel = 1.5
            dialogo_texto = "el vacio de consume... estas debilitado"
            dialogo_tiempo = 3.0
    if sentry_resaca_tiempo > 0:
        sentry_resaca_tiempo -= dt
        if sentry_resaca_tiempo <= 0:
            jugador.vel = 4.0
        
    
        
    cam_x = jugador.rect.centerx - ANCHO // 2
    cam_y = jugador.rect.centery - ALTO // 2
    
    ANCHO_MAPA = mapa.tmx_data.width * mapa.tmx_data.tilewidth
    ALTO_MAPA = mapa.tmx_data.height * mapa.tmx_data.tileheight
    cam_x = max(0, min(cam_x, ANCHO_MAPA - ANCHO))
    cam_y = max(0, min(cam_y, ALTO_MAPA - ALTO))
    
    if jugador.hp <= 0:
        estado = "GAMEOVER"
        print(estado)
    
    pantalla.fill((18, 18, 28))
    
    mapa.dibujar(pantalla, cam_x, cam_y)
    
    TAM_CASILLA = 55
    espacio = 8
    x_inicio = ANCHO - (TAM_CASILLA + espacio) * 5 -10
    y_hotbar = ALTO -TAM_CASILLA - 10
    
    for i, slot in enumerate(hotbar):
        x = x_inicio + i * (TAM_CASILLA + espacio)
        rect_slot = pygame.Rect(x, y_hotbar, TAM_CASILLA, TAM_CASILLA)
        
        if i == slot_seleccionado:
            pygame.draw.rect(pantalla, (60, 80, 120), rect_slot, border_radius=6)
            pygame.draw.rect(pantalla, blanco, rect_slot, 2, border_radius = 6)
        else:
            pygame.draw.rect(pantalla, (35, 38, 55),rect_slot, border_radius=6)
            pygame.draw.rect(pantalla, (100, 100, 130), rect_slot, 2, border_radius=6)
            
        num = fuente_chica.render(str(i +1), True, (200, 200, 200))
        pantalla.blit(num, (x + 4, y_hotbar + 2))
        
        
        if slot:
            if slot["tipo"] == "espada":
                pygame.draw.rect(pantalla, (200, 200, 220,), (x + 24, y_hotbar + 14, 6, 30))
                pygame.draw.rect(pantalla, (150, 150, 180), (x + 18, y_hotbar + 22, 18, 5))
            elif slot["tipo"] == "curar":
                img_rect = pocion_curar.get_rect(center=(x + TAM_CASILLA // 2, y_hotbar + TAM_CASILLA // 2))
                pantalla.blit(pocion_curar, img_rect)
            if slot["cantidad"] > 1:
                cant_txt = fuente_chica.render(f"x{slot['cantidad']}", True, blanco)
                pantalla.blit(cant_txt, (x + TAM_CASILLA - 24, y_hotbar + TAM_CASILLA - 18))

    
    if sentry_activo_tiempo > 0:
        overlay = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        overlay.fill((204, 255, 0, 100))
        pantalla.blit(overlay, (0, 0))

    
    for e in enemigos:
        e.dibujar(pantalla, cam_x, cam_y)   
    
    
    if ataque_duracion_visual > 0:
        if jugador.direccion == "abajo":
            sprite_actual = atq_izquierda_abajo
        elif jugador.direccion == "arriba":
            sprite_actual = atq_espalda
        elif jugador.direccion == "derecha":
            sprite_actual = atq_derecha
        else:
            sprite_actual = atq_izquierda
    elif sentry_activo_tiempo > 0:
        sprite_actual = superheroe
    else:
        if jugador.direccion == "abajo":
            sprite_actual = abajo
        elif jugador.direccion == "arriba":
            sprite_actual = arriba
        elif jugador.direccion == "derecha":
            sprite_actual = derecha
        else:
            sprite_actual = izquierda 
    
        
    pantalla.blit(sprite_actual, (jugador.rect.x - cam_x - 6, jugador.rect.y - cam_y - 6))
            
    #jugador


    
    if dialogo_tiempo > 0 and dialogo_texto:
        lineas = dialogo_texto.split("\n")
        alto_caja = len(lineas) * 30  + 25
        ancho_caja = 480
        rect_caja = pygame.Rect( ANCHO // 2 - ancho_caja // 2, ALTO - 40 - alto_caja, ancho_caja, alto_caja)
        pygame.draw.rect(pantalla, (30, 32, 48), rect_caja, border_radius=8)
        pygame.draw.rect(pantalla, (100, 220, 255), rect_caja, border_radius=8)
        for i, linea in  enumerate(lineas):
            texto_dlg = fuente.render(linea, True, blanco)
            rect_dlg = texto_dlg.get_rect(center=(ANCHO // 2, rect_caja.y + 22 + i *30))
            pantalla.blit(texto_dlg, rect_dlg)
        
    texto_oro = fuente.render(f"oro: {oro}", True, (255, 215, 0))
    pantalla.blit(texto_oro, (650, 20))
    if tiene_nucleo:
        texto_nuc = fuente.render("nucleo: SI", True, (100, 220, 255))
        pantalla.blit(texto_nuc, (650, 55))
    
    if pos_guia and jugador.rect.colliderect(pos_guia.inflate(60, 60)):
        texto_e = fuente.render("E: habla", True, blanco)
        pantalla.blit(texto_e, (pos_guia.x - cam_x, pos_guia.y - cam_y -25))
    

    
    pygame.draw.rect(pantalla, (200, 40, 40), (20, 20, 200, 20))
    pygame.draw.rect(pantalla, (50, 200, 100), (20, 20, 200 * (jugador.hp  / jugador.hp_max), 20))
    
    
    if sentry_activo_tiempo > 0:
        cx = jugador.rect.centerx - cam_x
        cy = jugador.rect.centery - cam_y
        t = pygame.time.get_ticks() / 100
        radio_visual = 250 + 10 * math.sin(t)
        sprite_actual = superheroe
        pygame.draw.circle(pantalla, (180, 100, 255), (cx, cy), int(radio_visual), 4)
        pygame.draw.circle(pantalla, (100, 220, 255), (cx, cy), int(radio_visual * 0.5), 2)
    
    
    if ataque_duracion_visual > 0:
        print("ad", ataque_direccion, "jd", jugador.direccion)
        cx = jugador.rect.centerx - cam_x
        cy = jugador.rect.centery - cam_y
        radio = ataque_radio
        rect_arco = pygame.Rect(cx - radio, cy - radio, radio * 2, radio * 2)
        
        if ataque_direccion == "abajo":
            ang_ini, ang_fin = math.radians(220), math.radians(320)
        elif ataque_direccion == "arriba":
            ang_ini, ang_fin = math.radians(40), math.radians(140)
        elif ataque_direccion == "derecha":
            ang_ini, ang_fin = math.radians(-50), math.radians(50)
        elif ataque_direccion == "izquierda":
            ang_ini, ang_fin = math.radians(130), math.radians(230) 
        pygame.draw.arc(pantalla, (200, 240, 255), rect_arco, ang_ini, ang_fin, 5)   
            
    pygame.display.flip()
    
pygame.quit()
sys.exit()
    
    
