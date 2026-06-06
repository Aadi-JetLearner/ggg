import pygame
import time
import random
frps = 61
SF = False

clock = pygame.time.Clock()
pygame.init()
Screen = pygame.display.set_mode((800,800))
x = 0

c = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/Flappy Bird Imgs/bg(1).png")
c = pygame.transform.scale(c,(800,800))
Screen.blit(c,(0,0))

mgrd = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/Flappy Bird Imgs/ground(1).png")
class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        image1 = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/Flappy Bird Imgs/bird1(1).png")
        image2 = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/Flappy Bird Imgs/bird2(1).png")
        image3 = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/Flappy Bird Imgs/bird3(1).png")

        
        self.BDIMG = [image1,image2,image3]
        self.il = 0
        self.image = self.BDIMG[self.il]
        self.count = 0
        self.rect = self.image.get_rect()
        self.rect.center = (100,400)
    def update(self,keys):
        self.count = self.count + 8
        if self.count%2 == 0:
            self.il = self.il+1
            if self.il == 2:
                self.il = 0
        self.image = self.BDIMG[self.il]
        if SF == True and keys[pygame.K_SPACE]:
            self.rect.y = self.rect.y - 4
        else:
            self.rect.y = self.rect.y + 4
class Pipe(pygame.sprite.Sprite):
    def __init__(self,posx,posy,oi):
        super().__init__()
        self.image = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/Flappy Bird Imgs/pipe(1).png")
        self.rect = self.image.get_rect()
        self.pipe_gap = 80
        if oi == 1:
           self.image =  pygame.transform.rotate(self.image,360)
           self.rect.topleft = posx,posy  + self.pipe_gap
        elif oi == 0:
           self.image =  pygame.transform.rotate(self.image,180)
           self.image = pygame.transform.scale(self.image,(78,395))
           self.rect.bottomleft = posx,posy - self.pipe_gap
    def update(self):
        self.rect.x = self.rect.x - 12
        if self.rect.x <= -75:
            self.kill()

        
P = pygame.sprite.Group() 



        
        





bird = Bird()      
birdgroup = pygame.sprite.Group()
birdgroup.add(bird)
     



pygame.display.update()





ST = pygame.time.get_ticks()
while True:
    clock.tick(frps)
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
        if i.type == pygame.KEYDOWN:
            if i.key == pygame.K_SPACE:
                SF = True
        #else:
            #SF = False

    Screen.blit(c,(0,0))
    x = x - 2
    if x == -80:
        x = 0

    pipe_height = random.randint(-100,100)
    
    if pygame.time.get_ticks() - ST >= 1000:  
         pi = Pipe(800,pipe_height +400,1)
         pip = Pipe(800,pipe_height + 400,0)
         P.add(pi)
         P.add(pip)
         ST = pygame.time.get_ticks()

    
    
     



    
    
    
    keys = pygame.key.get_pressed()
    birdgroup.draw(Screen)
    birdgroup.update(keys)
    Screen.blit(mgrd,(x,632))
    
    
    P.draw(Screen)
    P.update()
    
    pygame.display.update()
    
