import pygame   
import math

class Enemigo:
    def __init__(self, x, y, vel=1.5, hp=30, nombre="Fantasma"):
        self.x = x
        self.y = y
        self.vel = vel
        self.hp = hp
        self.nombre = nombre
        self.dir = 1
        self.cooldown = 0.0
        self.rect = pygame.Rect(x - 14, y - 14, 28, 28)
        self.x_min = x - 100
        self.x_max = x + 100
    def actualizar(self, jugador, paredes, dt):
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
    
    def dibujar(self, pantalla, cam_x, cam_y):
        ex = self.x - cam_x
        ey = self.y - cam_y
        pygame.draw.circle(pantalla, (255, 70, 85), (ex, ey), 14)
        
    def recibir_danio(self, cantidad):
        self.hp -= cantidad
        
        
        
        
class Personaje:
    def __init__(self, x, y, vel=2, hp=30, nombre="personaje"):
        self.x = x
        self.y = y
        self.vel = vel
        self.hp = hp
        self.nombre = nombre
        self.dir = 1
        self.cooldown = 0.0
        self.rect = pygame.Rect(x - 14, y - 14, 28, 28)
        self.x_min = x - 100
        self.x_max = x + 100
    def actualizar(self, jugador, paredes, dt):
        pass
    def dibujar(self, pantalla, cam_x, cam_y):
        ex = self.x - cam_x
        ey = self.y - cam_y
        pygame.draw.circle(pantalla, (255, 70, 85), (ex, ey), 14)
        
    def recibir_danio(self, cantidad):
        self.hp -= cantidad
        
        
        