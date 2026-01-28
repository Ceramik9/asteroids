import pygame
import sys
from constants import *
from logger import log_state
from logger import log_event
from player import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    print("Starting Asteroids with pygame version:", pygame.version.ver)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)
    
    AsteroidField()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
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

        for asteroid in asteroids:
            if asteroid.colides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.colides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
                    


        pygame.display.flip()

        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                return
    
    
    


if __name__ == "__main__":
    main()
