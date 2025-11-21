import pygame, pyautogui
pygame.init()
W, H = pyautogui.size() 
sky = pygame.display.set_mode((W, H))
pygame.display.set_caption("Flappy Bird")
bg = pygame.transform.scale(pygame.image.load("mariobg.png"), (W, H))
ground = pygame.transform.rotate(pygame.transform.scale(pygame.image.load("marioground2.png"), (H*2, W//10)), 90)
ground_y = -100
vertical_speed = 7  

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.birds = []
        self.image = pygame.transform.scale(pygame.image.load("mariohatwings.png"), (50, 50))
        #self.birds.append(pygame.transform.scale(pygame.image.load("mariohatwings.png"), (50, 50)))
        self.index = 0
        #self.image = self.birds[0]
        self.rect = self.image.get_rect()
        self.rect.center = W//4, H//2
        self.gravity = 0
        self.counter = 0
    def update(self):
        self.index += 1
        if self.index > 2:
            self.index = 0
        #self.image = self.birds[0]
group = pygame.sprite.Group()
bird = Bird()
group.add(bird)
    
while True:
  
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    ground_y -= vertical_speed
    sky.blit(bg, (0, 0))
    gy = int(ground_y)
    sky.blit(ground, (W - 200, ground_y))
    group.draw(sky)
    print(ground_y)
    # sky.blit(ground, (0, H - H//4 + gy + ground.get_height()))
    if ground_y <= -400:
        ground_y = 0

    pygame.display.update()

