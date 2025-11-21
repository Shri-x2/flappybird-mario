import pygame, pyautogui, random
pygame.init()
W, H = pyautogui.size() 
sky = pygame.display.set_mode((W, H))
pygame.display.set_caption("Flappy Bird")
fly = False
gameover = False
bg = pygame.transform.scale(pygame.image.load("flappybirdbg.png"), (W, H))
ground = pygame.transform.scale(pygame.image.load("ground.png"), (W*1.5, H//4))
groundx = 0
scrollspeed = 5
class Bird(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.birds = []
        for i in range(3):
            self.birds.append(pygame.transform.scale(pygame.image.load("bird" + str(i+1) + ".png"), (50, 50)))
        self.index = 0
            #(f"bird{1+1}.png")
        self.image = self.birds[0]
        self.rect = self.image.get_rect()
        # self.x = W//4
        # self.y = H//2
        self.rect.center = 100, H//2
        self.gravity = 0
        self.counter = 0
    def update(self):
        if fly:
            self.gravity += 1
            if self.gravity > 8:
                self.gravity = 8
            if pygame.mouse.get_pressed()[0] == 1:
                self.gravity = -10
            if self.rect.bottom < H*(3/4):
                self.rect.y += self.gravity
                print(self.rect.y)
            self.index+=1
            if self.index > 2:
                self.index=0
            self.image = self.birds[self.index]
group = pygame.sprite.Group()
bird = Bird()
group.add(bird)
while True:
    sky.blit(bg, (0, 0))
    sky.blit(ground, (groundx, H - H//4))
    group.draw(sky)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    if fly and not gameover:
        groundx -= scrollspeed
        if groundx < -W//2:
            groundx = 0
        
        bird.update()
    if not gameover and not fly and pygame.mouse.get_pressed()[0]:
        fly = True
    pygame.display.update()
    
