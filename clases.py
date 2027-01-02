import pygame   
import math   
import pytmx     
        
class Personaje:
    def __init__(self, x, y, vel=8, hp=100, hp_max=100, nombre="domador"):
        self.x = x
        self.y = y
        self.vel = vel
        self.hp = hp
        self.hp_max = hp_max
        self.nombre = nombre   
        self.direccion = "abajo"
        self.rect = pygame.Rect(x, y, 50, 50)
        

    def dibujar(self, pantalla, cam_x, cam_y):
      pass
        
    def recibir_danio(self, cantidad):
        self.hp -= cantidad
        
        
    def mover(self, teclas, paredes):
        dx = 0
        dy = 0
        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            dx -=  self.vel
        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            dx += self.vel
        if teclas[pygame.K_s] or teclas[pygame.K_DOWN]:
            dy += self.vel
        if teclas[pygame.K_w] or teclas[pygame.K_UP]:
            dy -= self.vel
        
        if dx > 0:
            self.direccion = "derecha"
        elif dx < 0:
            self.direccion = "izquierda"
        if dy > 0:
            self.direccion = "abajo"
        elif dy < 0:
            self.direccion = "arriba"
        
        self.rect.x += dx
        for pared in paredes:
            if self.rect.colliderect(pared):
                self.rect.x -= dx
                break
            
        self.rect.y += dy
        for pared in paredes:
            if self.rect.colliderect(pared):
                self.rect.y -= dy
                break
            
        self.x = self.rect.x
        self.y = self.rect.y
        

        
class Enemigo:
    def __init__(self, x, y, home_x, home_y, vel=0.5, hp=30, nombre="Fantasma"):
        self.x = x
        self.y = y
        self.home_x = home_x
        self.home_y = home_y
        self.vel = vel
        self.hp = hp
        self.hp_max = hp
        self.nombre = nombre
        self.dir = 1
        self.cooldown = 0.0
        self.rect = pygame.Rect(x - 14, y - 14, 28, 28)
        self.x_min = x - 60
        self.x_max = x + 60
        self.estado = "patrulla"
    def actualizar(self, jugador, paredes, dt):
       dx = jugador.rect.centerx - self.x
       dy = jugador.rect.centery - self.y
       distancia = math.hypot(dx, dy)
       v_x = self.x
       v_y = self.y
       
       if self.cooldown  > 0:
           self.cooldown -= dt
       
       if distancia < 180:
           self.estado = "persecucion"
       elif self.estado == "persecucion" and distancia >= 180:
           self.estado = "volviendo"
       elif self.estado == "volviendo":
           dist_home = math.hypot(self.home_x - self.x, self.home_y - self.y)
           if dist_home < 25:
               self.estado = "patrulla"        
        
       if self.estado == "persecucion":
           if distancia > 20:
               self.x += (dx / distancia) * self.vel
               self.y += (dy / distancia) * self.vel
           if distancia < 40 and self.cooldown <= 0:
               jugador.hp -= 10
               self.cooldown = 3
               
       elif self.estado == "volviendo":
           dx_home = self.home_x - self.x
           dy_home = self.home_y - self.y
           dist_home = math.hypot(dx_home, dy_home)
           if dist_home > 5:
               self.x += (dx_home / dist_home) * self.vel
               self.y += (dy_home / dist_home) * self.vel
               
       elif self.estado == "patrulla":
           self.x += self.vel * self.dir
            
           
        
       if distancia  > 200:
           dx_home = self.home_x - self.x
           dy_home = self.home_y - self.y
           dist_home = math.hypot(dx_home, dy_home)
           if dist_home > 30:
               self.x += (dx_home / dist_home) * self.vel
               self.y += (dy_home / dist_home) * self.vel
           else:
               self.x += self.vel * self.dir
               if self.x <= self.x_min:
                   self.dir = 1
               elif self.x >= self.x_max:
                   self.dir = -1

                      
               
           
           self.x_min = self.x - 100
           self.x_max = self.x + 100
           self.x += self.vel * self.dir
           if self.x <= self.x_min:
               self.dir = 1
           elif self.x >= self.x_max:
               self.dir = -1
        
       else:
           if distancia > 20:
               self.x += (dx / distancia) * self.vel
               self.y += (dy / distancia) * self.vel
           if distancia < 40 and self.cooldown <= 0:
               jugador.hp -= 10
               self.cooldown = 3
               
               
       self.rect.x = self.x - 14
       for pared in paredes:
           if self.rect.colliderect(pared):
               self.x = v_x
               self.rect.x = v_x - 14
               if distancia  > 200:
                   self.dir = -self.dir
               break
           
       self.rect.y = self.y - 14
       for pared in paredes:
           if self.rect.colliderect(pared):
               self.y = v_y 
               self.rect.y =  v_y - 14
               break
    
    def dibujar(self, pantalla, cam_x, cam_y):
        ex = self.x - cam_x
        ey = self.y - cam_y
        pygame.draw.circle(pantalla, (255, 70, 85), (ex, ey), 14)
        pygame.draw.rect(pantalla, (200, 40, 40), (ex - 15, ey - 22, 30, 4))
        if self.hp_max  > 0:
            pygame.draw.rect(pantalla, (50, 200, 100),
                             (ex - 15, ey - 22, 30 * (self.hp / self.hp_max), 4))
        
    def recibir_danio(self, cantidad):
        self.hp -= cantidad        
     
     
     
     
class Escenario:
        def __init__(self, archivo_tmx):
           self.tmx_data = pytmx.load_pygame(archivo_tmx)
           self.paredes = []
           self.objetos = []
           self.spawn = []
           self.spawn = None
           self._cargar_capas()
           self._cargar_objetos()
           
        def _cargar_capas(self):
            for layer in self.tmx_data.visible_layers:
                if isinstance(layer, pytmx.TiledTileLayer) and layer.name == "paredes":
                    for x, y, gid in layer:
                        if gid != 0:
                            self.paredes.append(pygame.Rect(
                                x * self.tmx_data.tilewidth,
                                y * self.tmx_data.tileheight,
                                self.tmx_data.tilewidth,
                                self.tmx_data.tileheight))
                            
        def _cargar_objetos(self):
            for obj in self.tmx_data.objects:
                if obj.name == "spawn":
                    self.spawn = (obj.x, obj.y)
                self.objetos.append(obj)
                
        def dibujar(self, pantalla, cam_x, cam_y):
            #dibujar cpas
            for layer in self.tmx_data.visible_layers:
                if isinstance(layer, pytmx.TiledTileLayer):
                    for x, y, gid in layer:
                        tile = self.tmx_data.get_tile_image_by_gid(gid)
                        if tile:
                            pantalla.blit(tile, (x * self.tmx_data.tilewidth - cam_x,
                                                 y * self.tmx_data.tileheight - cam_y))
                            
            for obj in self.objetos:
                if obj.image:
                    ancho_obj = int(obj.width)
                    alto_obj = int(obj.height)
                    if ancho_obj > 0 and alto_obj > 0:
                        imagen_escalada = pygame.transform.scale(obj.image, (ancho_obj, alto_obj))
                        pantalla.blit(imagen_escalada, (obj.x - cam_x, obj.y - cam_y))
                    else:
                        pantalla.blit(obj.image, (obj.x - cam_x, obj.y - cam_y))