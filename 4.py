import pygame
pygame.init()
screen = pygame.display.set_mode((1920,1080))
pygame.display.set_caption("Test")
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0,0,0))
    pygame.display.update()
pygame.quit()