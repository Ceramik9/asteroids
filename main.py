import pygame
from constants import *
from logger import log_state

def main():
    print("Starting Asteroids with pygame version:", pygame.version.ver)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.time.Clock()
    dt = 0
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                pygame.time.Clock.tick(60)
                return
    screen.fill("black")
    display.flip()
    
    
    


if __name__ == "__main__":
    main()
