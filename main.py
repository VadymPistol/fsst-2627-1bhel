import pygame

pygame.init() 

FPS = 60

# 1. Fenster
resolution = WIDTH, HEIGHT = (1024, 768) #<-- tupl von 2 Zahlen
screen = pygame.display.set_mode(resolution)
clock = pygame.time.Clock()

# Spieler anlegen
w, h = 100, 100
x = (WIDTH - w) / 2
y = (HEIGHT - h) / 2
player = pygame.Rect(x, y, w, h)

# 2. Game loop
running = True
while running:

    # 3. Event Handler
    events = pygame.event.get() #<-- Liste mit events
    for event in events: #<-- for-each Schleife
        if event.type == pygame.QUIT:
            running = False

    # Rendering
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 150, 0), player)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()