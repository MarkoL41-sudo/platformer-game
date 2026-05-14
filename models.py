import pygame

GRAVITY = 0.5

WHITE  = (255,255,255)
BLACK  = (0,0,0)
RED    = (255,0,0)
GREEN  = (0,255,0)
BLUE   = (0,0,255)
ORANGE = (255,165,0)

class GameObject:
    def __init__(self, x, y, width, height, colour):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.colour = colour
    
    def draw(self, surface):
        pygame.draw.rect(surface, self.colour,
                         (self.x, self.y, self.width, self.height))
    
    def update(self, screen_width, screen_height):
        pass

    def get_hitbox(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

class Player(GameObject):

    def __init__(self, x, y):
        super().__init__(x, y, 20, 30, GREEN)

        self.vx = 0
        self.vy = 0
        self.speed = 5
        self.jump_power = -12
        self.is_jumping = False
        self.health     = 100
        self.max_health = 100
    
    def update(self, screen_width, screen_height):
        keys = pygame.key.get_pressed()
        # {"W":False,"A": False,"S":True,...}
        self.vx = 0

        if keys[pygame.K_a] and self.x > 0:
            self.vx = -self.speed
        
        if keys[pygame.K_d] and self.x + self.width < screen_width:
            self.vx = self.speed

        if keys[pygame.K_SPACE] and not self.is_jumping:
            self.vy = self.jump_power
            self.is_jumping = True
        
        self.vy += GRAVITY

        self.x += self.vx
        self.y += self.vy
    
    def is_alive(self):
        return self.health > 0
    
    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0
    
    def land(self):
        self.is_jumping = False
        self.vy = 0

class Platform(GameObject):
    def __init__(self, x, y, width):
        super().__init__(x, y, width, 15, BLUE)
