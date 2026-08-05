from player import Player
import pygame
def main():
    pygame.init()
    from constants import SCREEN_WIDTH, SCREEN_HEIGHT
    from logger import log_state
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0.0

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()
        screen.fill("black")
        
        player.draw(screen)
        for event in pygame.event.get():
            if pygame.QUIT == event.type:
                return
        pygame.display.flip()
        dt = clock.tick(60) / 1000.0


    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
