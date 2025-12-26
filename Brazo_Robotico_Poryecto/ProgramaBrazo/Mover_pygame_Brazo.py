import pygame
import serial
import sys

# --- CONFIG ---
SERIAL_PORT = "COM3"      # Linux: "/dev/ttyUSB0"
BAUD_RATE   = 115200
STEP        = 5           # grados por pulsación

# --- Inicializa Serial ---
try:
    arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
except Exception as e:
    print("Error abriendo puerto:", e)
    sys.exit(1)

# --- Inicializa Pygame ---
pygame.init()
screen = pygame.display.set_mode((300, 150))
pygame.display.set_caption("Control Servo MG90S")
font = pygame.font.SysFont(None, 48)

current_angle = 90

def send_angle(angle):
    arduino.write(f"SET:{angle}\n".encode())

send_angle(current_angle)  # posición inicial

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                current_angle = min(180, current_angle + STEP)
                send_angle(current_angle)
            elif event.key == pygame.K_DOWN:
                current_angle = max(0, current_angle - STEP)
                send_angle(current_angle)

    # Lee respuesta opcional del Arduino
    if arduino.in_waiting:
        line = arduino.readline().decode().strip()
        if line.startswith("ANGLE:"):
            current_angle = int(line.split(":")[1])

    # --- Dibujar ---
    screen.fill((30, 30, 30))
    txt = font.render(f"Ángulo: {current_angle}°", True, (200, 200, 0))
    screen.blit(txt, (40, 50))
    pygame.display.flip()
    clock.tick(30)

arduino.close()
pygame.quit()
