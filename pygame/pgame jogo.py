import pygame

pygame.init()

win = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Meu jogo")

gameon = True
#elements
player = pygame.image.load("Barukke_png.png").convert_alpha()
player = pygame.transform.scale(player, (100, 100))
player_rect = player.get_rect(topleft=(400, 300))

while gameon:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            gameon = False
    
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_d:
                player_rect.x += 10

            if evento.key == pygame.K_a:
                player_rect.x -= 10
                
            if evento.key == pygame.K_w:
                player_rect.y -= 10
            
            if evento.key == pygame.K_s:
                player_rect.y += 10
    
    win.fill((0, 0, 255))
    win.blit(player, player_rect)
    
    pygame.display.flip()

pygame.quit()