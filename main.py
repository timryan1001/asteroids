import pygame
from constants import *
from logger import log_state, log_event
from player import Player
from asteroidfield import *
from asteroid import *
from shot import *
import sys

def main():
	pygame.init()
	
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = updatable
	Player.containers = (updatable, drawable)
	Shot.containers = (shots, updatable, drawable)

	asteroid_field = AsteroidField()
	player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print (f"Screen width: {SCREEN_WIDTH}")
	print (f"Screen height: {SCREEN_HEIGHT}")
	clock = pygame.time.Clock()
	x = SCREEN_WIDTH / 2
	y = SCREEN_HEIGHT / 2
	player = Player(x, y)
	dt = 0
	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		updatable.update(dt)
		for asteroid in asteroids:
			if player.collides_with(asteroid):
				log_event("player_hit")
				print("Game Over!")
				sys.exit()
			for shot in shots:
				if shot.collides_with(asteroid):
					log_event("asteroid_shot")
					asteroid.split()
					shot.kill()
		screen.fill("black")

		for draw in drawable:
			draw.draw(screen)
		pygame.display.flip()    
		dt = clock.tick(60) / 1000


if __name__ == "__main__":
	main()
