import pygame
pygame.init()
SCREEN_WIDTH , SCREEN_HEIGHT = 500, 500
surface = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("Adding images and text...")

bg = pygame.transform.scale(pygame.image.load("bg.jpeg").convert(),(SCREEN_WIDTH, SCREEN_HEIGHT))

yoga = pygame.transform.scale(pygame.image.load("yoga.jpeg").convert_alpha(),(200, 200))

yoga_rect = yoga.get_rect(center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))

text = pygame.font.Font(None, 36).render("Practice yoga everyday!", True, pygame.Color("black"))
text_rect = text.get_rect(center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 110))

def game_loop():
    clock = pygame.time.Clock()
    running = True
    while running: 
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        surface.blit(bg, (0,0))
        surface.blit(yoga, yoga_rect)
        surface.blit(text, text_rect)
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()
if __name__ == "__main__":
    game_loop()