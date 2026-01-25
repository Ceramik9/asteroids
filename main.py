import pygame
from constants import *
from logger import log_state
from player import *




def main():
    print("Starting Asteroids with pygame version:", pygame.version.ver)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player_one = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
    game_clock = pygame.time.Clock()
    dt = 0

    while True:
        log_state()
        game_clock.tick(60)
        dt = game_clock.tick(60) / 1000
        screen.fill("black")
        updatable.update(dt)
        for object in drawable:
            object.draw(screen)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                return
    
    
    


if __name__ == "__main__":
    main()
