import pygame as pg
import sys
import random
# Inicializar Pygame
pg.init()

# Definir colores
white = (255, 255, 255)
black = (0, 0, 0)
azul_pastel = (132, 171, 156)

obstaculos=14
proyectil = pg.image.load("pelusa_chupada.png")  # Reemplaza con la ruta correcta
pelusa = pg.image.load("pelusa.png")  # Reemplaza con la ruta correcta
pez = pg.image.load("pez.png")
ave = pg.image.load("ave.png")
charcos = [pg.image.load("charco.png") for _ in range(obstaculos)]
charcos_cords = [(random.randint(100,700),random.randint(100,500)) for _ in range(obstaculos)]
ave_cords = (random.randint(100,700),random.randint(100,500))
# Obtener la superficie de la imagen (opcional, pero recomendado para mejor rendimiento)
#pelusa = pelusa.convert_alpha()  # Convertir a formato nativo del sistema
pez_esta_vivo = True


# Definir dimensiones de la ventana
screen_width = 800
screen_height = 600
screen = pg.display.set_mode((screen_width, screen_height))
pg.display.set_caption("La aventura de pelusa")

# Definir el cubo
cube_size = 32
cube_x = screen_width // 2 - cube_size // 2
cube_y = screen_height // 2 - cube_size // 2
cube_speed_x = 0
cube_speed_y = 0
speed = 0.75
# Bucle principal del juego
proyectil_pos_x = cube_x
proyectil_pos_y = cube_y
proyectil_speed_x = 0
proyectil_speed_y = 0
rect_pez = pez.get_rect()
rect_pelusa = pelusa.get_rect()

pez_cords = (random.randint(100,700),random.randint(100,500))
running = True

cube_x += cube_speed_x
cube_y += cube_speed_y
rect_pelusa.x = cube_x
rect_pelusa.y = cube_y
rect_pez.x = pez_cords[0]
rect_pez.y = pez_cords[1]
temp_cube_x = cube_speed_x
temp_cube_y = cube_speed_y

cool_down_shoot = 0
proyectil_speed = 1
proyectil_exist = False
while running:
    # Manejar eventos
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_LEFT:
                cube_speed_x = -speed
            if event.key == pg.K_RIGHT:
                cube_speed_x = speed
            if event.key == pg.K_UP:
                cube_speed_y = -speed
            if event.key == pg.K_DOWN:
                cube_speed_y = speed
            if event.key == pg.K_r:
                pez_cords = (random.randint(100,700),random.randint(100,500))
                pez_esta_vivo = True
                charcos_cords = [(random.randint(100,700),random.randint(100,500)) for _ in range(obstaculos)]
            if event.key == pg.K_d:
                if proyectil_exist == False:
                    proyectil_pos_x = cube_x
                    proyectil_pos_y = cube_y
                    proyectil_exist = True
                    proyectil_speed_x = -proyectil_speed
                    proyectil_speed_y = 0
                else:
                    if proyectil_pos_x >screen_width or proyectil_pos_x < 0 or proyectil_pos_y >screen_height or proyectil_pos_y < 0:
                        proyectil_pos_x = cube_x
                        proyectil_pos_y = cube_y
                        proyectil_exist = False
            if event.key == pg.K_a:
                if proyectil_exist == False:
                    proyectil_pos_x = cube_x
                    proyectil_pos_y = cube_y
                    proyectil_exist = True
                    proyectil_speed_x = proyectil_speed
                    proyectil_speed_y = 0
                else:
                    if proyectil_pos_x >screen_width or proyectil_pos_x < 0 or proyectil_pos_y >screen_height or proyectil_pos_y < 0:
                        proyectil_pos_x = cube_x
                        proyectil_pos_y = cube_y
                        proyectil_exist = False
            if event.key == pg.K_s:
                if proyectil_exist == False:
                    proyectil_pos_x = cube_x
                    proyectil_pos_y = cube_y
                    proyectil_exist = True
                    proyectil_speed_y = -proyectil_speed
                    proyectil_speed_x = 0
                else:
                    if proyectil_pos_x >screen_width or proyectil_pos_x < 0 or proyectil_pos_y >screen_height or proyectil_pos_y < 0:
                        proyectil_pos_x = cube_x
                        proyectil_pos_y = cube_y
                        proyectil_exist = False
            if event.key == pg.K_w:
                if proyectil_exist == False:
                    proyectil_pos_x = cube_x
                    proyectil_pos_y = cube_y
                    proyectil_exist = True
                    proyectil_speed_y = proyectil_speed
                    proyectil_speed_x = 0
                else:
                    if proyectil_pos_x >screen_width or proyectil_pos_x < 0 or proyectil_pos_y >screen_height or proyectil_pos_y < 0:
                        proyectil_pos_x = cube_x
                        proyectil_pos_y = cube_y
                        proyectil_exist = False
        if event.type == pg.KEYUP:
            if event.key == pg.K_LEFT or event.key == pg.K_RIGHT:
                cube_speed_x = 0
            if event.key == pg.K_UP or event.key == pg.K_DOWN:
                cube_speed_y = 0

    dx, dy = player.rect.x - self.rect.x, player.rect.y - self.rect.y
    dist = math.hypot(dx, dy)
    dx, dy = dx / dist, dy / dist
    self.rect.x += dx * self.speed
    self.rect.y += dy * self.speed

    temp_cube_x = cube_x + cube_speed_x
    temp_cube_y = cube_y + cube_speed_y
    temp_rect_pelusa = pelusa.get_rect()
    temp_rect_pelusa.x = temp_cube_x
    temp_rect_pelusa.y = temp_cube_y
    
    for charco, charco_cord in zip(charcos, charcos_cords):
        rect_charco = charco.get_rect()
        rect_charco.x = charco_cord[0]
        rect_charco.y = charco_cord[1]
        if temp_rect_pelusa.colliderect(rect_charco):
            cube_speed_x = 0
            cube_speed_y = 0
        else:
            cube_speed_x = cube_speed_x
            cube_speed_y = cube_speed_y
    # Actualizar posición del cubo
    cube_x += cube_speed_x
    cube_y += cube_speed_y

    
    rect_pelusa.x = cube_x
    rect_pelusa.y = cube_y
    rect_pez.x = pez_cords[0]
    rect_pez.y = pez_cords[1]

    # Limitar el movimiento dentro de la pantalla


    if cube_x < 0:
        cube_x = 0
    elif cube_x > screen_width - cube_size:
        cube_x = screen_width - cube_size
    if cube_y < 0:
        cube_y = 0
    elif cube_y > screen_height - cube_size:
        cube_y = screen_height - cube_size

    # Limpiar la pantalla
    screen.fill(azul_pastel)

    # Dibujar el cubo
    screen.blit( pelusa, (cube_x, cube_y, cube_size, cube_size))

    if proyectil_exist:
        proyectil_pos_x -= proyectil_speed_x
        proyectil_pos_y -= proyectil_speed_y
        screen.blit(proyectil, (proyectil_pos_x, proyectil_pos_y, cube_size, cube_size))

    
    if rect_pelusa.colliderect(rect_pez):
        pez_esta_vivo = False

    if pez_esta_vivo:
        screen.blit( pez, (pez_cords))

    for charco, charco_cord in zip(charcos, charcos_cords):
        screen.blit( charco, (charco_cord))

    # Actualizar la pantalla
    pg.display.flip()

# Salir de Pygame
pg.quit()
sys.exit()