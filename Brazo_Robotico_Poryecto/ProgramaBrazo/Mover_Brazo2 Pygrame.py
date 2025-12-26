import pygame, serial, sys

SERIAL_PORT = "COM3"        # Linux: "/dev/ttyUSB0"
BAUD_RATE   = 115200
STEP        = 5             # grados por pulsación

# Rangos seguros (coinciden con el Arduino)
ranges = {
    0: (0, 180),   # Base
    1: (0, 70),    # Gripper
    2: (130, 180), # Eslabón 1
    3: (120, 180)  # Eslabón 2
}

# Ángulos iniciales
angles = {0:90, 1:0, 2:150, 3:150}
names  = {0:"Base", 1:"Gripper", 2:"Eslabón1", 3:"Eslabón2"}

try:
    arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
except Exception as e:
    print("Error puerto:", e)
    sys.exit(1)

def send_angle(ch, ang):
    arduino.write(f"SET:{ch},{ang}\n".encode())

pygame.init()
screen = pygame.display.set_mode((400, 260))
pygame.display.set_caption("Brazo Robótico")
font = pygame.font.SysFont(None, 32)
selected = 0
for ch, ang in angles.items():
    send_angle(ch, ang)

clock = pygame.time.Clock()
running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_ESCAPE:
                running = False
            elif e.key == pygame.K_TAB:
                selected = (selected + 1) % 4    # cambia servo
            elif e.key == pygame.K_UP:
                mn, mx = ranges[selected]
                angles[selected] = min(mx, angles[selected] + STEP)
                send_angle(selected, angles[selected])
            elif e.key == pygame.K_DOWN:
                mn, mx = ranges[selected]
                angles[selected] = max(mn, angles[selected] - STEP)
                send_angle(selected, angles[selected])

    screen.fill((25,25,25))
    y = 40
    for ch in range(4):
        color = (255,220,0) if ch == selected else (180,180,180)
        txt = f"{names[ch]}: {angles[ch]}°"
        screen.blit(font.render(txt, True, color), (40, y))
        y += 40
    screen.blit(font.render("↑/↓ = mover  TAB = cambiar servo", True, (100,200,255)), (20, y+20))
    pygame.display.flip()
    clock.tick(25)

arduino.close()
pygame.quit()
