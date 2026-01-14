import pygame
from circleshape import CircleShape
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)
		self.x = x
		self.y = y
		self.radius = radius

	def draw(self, surface):
		pygame.draw.circle(surface=surface, color="white", center=self.position, radius=self.radius, width = LINE_WIDTH)


	def update(self, dt):
		# on each frame, add (self.velocity * dt)
		self.position += (self.velocity * dt)

	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return 
		else:
			log_event("asteroid_split") 
			angle = random.uniform(20, 50)
			new_vector_1 = self.velocity.rotate(angle)
			new_vector_2 = self.velocity.rotate(-angle)
			new_radius = self.radius - ASTEROID_MIN_RADIUS
			new_asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
			new_asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
			new_asteroid_1.velocity = new_vector_1 * 1.2
			new_asteroid_2.velocity = new_vector_2 * 1.2

