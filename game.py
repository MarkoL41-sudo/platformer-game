import pygame
from models import Player, Platform

WHITE  = (255,255,255)
BLACK  = (0,0,0)
RED    = (255,0,0)
GREEN  = (0,255,0)
BLUE   = (0,0,255)
ORANGE = (255,165,0)

class Game:

    def __init__(self, width, height):
        self.width     = width
        self.height    = height
        self.game_over = False
        self.clock     = pygame.time.Clock()

        self.player    = Player(50, height - 100)
        self.platforms = []

        pygame.init()
        self.screen    = pygame.display.set_mode((self.width,self.height))
        pygame.display.set_caption('Platforming Game')
        
        self.font = pygame.font.Font(None, 36)

    def game_loop(self):
        while True:
            """
            game = platformer
            lag = 0
            game type = anything but fortnite
            """
            self.handle_input()
            self.update()
            self.draw()
            self.clock.tick(60)
    
    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

    def update(self):
        if not self.player.is_alive():
            return
        
        self.player.update(self.width, self.height)

    def draw(self):
        self.screen.fill(BLACK)
        
        self.player.draw(self.screen)

        pygame.display.update()