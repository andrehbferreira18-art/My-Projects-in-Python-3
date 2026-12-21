
import pygame

pygame.init()

tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Meu primeiro pgame")

rodando = True
#elementos
cube = pygame.Rect(0, 150, 100, 100)
chao = pygame.Rect(0, 0, 800, 200)
balaofl = pygame.Rect(145, 150, 175, 100)
fonte = pygame.font.SysFont("Arial", 40)
#pngs
png = pygame.image.load("Barukke_png.png").convert_alpha()
png = pygame.transform.scale(png, (100, 100))

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    tela.fill((0, 0, 255)) #Red, Green, Blue
    pygame.draw.rect(tela, (255, 0, 0), cube)
    pygame.draw.rect(tela, (0, 255, 0), chao)
    texto = fonte.render("Tô fugindo!", True, (0, 0, 0))
    texto2 = fonte.render("By Barukke", True, (255, 255, 255))
    pygame.draw.rect(tela, (255, 255, 255), balaofl)
    tela.blit(texto, (150, 175))
    tela.blit(texto2, (0, 100))
    tela.blit(png, (0, 0))
    cube.x = cube.x + 1
    cube.y = 300 
    chao.x = 0
    chao.y = 400
    
    pygame.display.flip()

pygame.quit()