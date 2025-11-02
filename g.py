import pygame
pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 1400, 1000
display_surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("play")
background_image = pygame.transform.scale(pygame.image.load("intro.jpg"), (SCREEN_WIDTH, SCREEN_HEIGHT))
charecter_image = pygame.transform.scale(pygame.image.load("lo.png"), (800,600))
charecter_rect = charecter_image.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
text = pygame.font.Font(None, 50).render('press w to start', True,pygame.Color('red'))
text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2+110))
clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
          
    display_surface.blit(background_image, (0, 0))
    display_surface.blit(charecter_image, charecter_rect)
    display_surface.blit(text, text_rect)
    pygame.display.flip()
    clock.tick(30)