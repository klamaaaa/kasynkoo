import pygame
import random

class Player:
    def __init__(self):
        self.x_cord = 150
        self.y_cord = 150
        self.width = 25
        self.height = 25
        self.speed = 5
        self.facing = "UP"

        self.hitbox = pygame.Rect(self.x_cord, self.y_cord, self.width, self.height)

        originimage = pygame.image.load("player.png")
        self.image = pygame.transform.scale(originimage, (self.width, self.height))

    def tick(self): # raz na wykonanie petli
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            self.y_cord -= 1 * self.speed
            self.facing = "UP"

        if keys[pygame.K_s]:
            self.y_cord += 1 * self.speed
            self.facing = "DOWN"

        if keys[pygame.K_a]:
            self.x_cord -= 1 * self.speed
            self.facing = "LEFT"

        if keys[pygame.K_d]:
            self.x_cord += 1 * self.speed
            self.facing = "RIGHT"

        self.hitbox = pygame.Rect(self.x_cord, self.y_cord, self.width, self.height)

    def draw(self, surface):
        surface.blit(self.image, (self.x_cord, self.y_cord))

class UI:
    def __init__(self):
        self.x_cord = 10
        self.y_cord = 10

        pygame.font.init()
        self.font = pygame.font.SysFont("Arial", 30, bold=True)

    def draw(self, target_surface, balance):
        text = self.font.render("Balance: " + str(balance) + " $", True, (255, 215, 0))
        target_surface.blit(text, (self.x_cord, self.y_cord))

class Automat1:
    def __init__(self, x, y):
        self.x_cord = x
        self.y_cord = y
        self.width = 50
        self.height = 50

        originimage = pygame.image.load("automat1.png")
        self.image = pygame.transform.scale(originimage, (self.width, self.height))

        self.hitbox = pygame.Rect(self.x_cord, self.y_cord, self.width, self.height)

        self.menu_background = pygame.Surface((200, 200))
        self.menu_background.fill((50, 50, 50))

    def draw(self, surface):
        surface.blit(self.image, (self.x_cord, self.y_cord))

    def Using(self, surface):
        surface.blit(self.menu_background, (200, 150))


class Automat1Menu:
    def __init__(self, screen_width, screen_height):
        self.width = 500
        self.height = 400 
        self.stawka = 10
        self.x = (screen_width - self.width) // 2
        self.y = (screen_height - self.height) // 2

        self.surface = pygame.Surface((self.width, self.height))
        self.surface.fill((40, 40, 40))

        self.isspinning = False
        self.result = [0, 0, 0]
        self.spintimer = 0

        with open('score.txt', 'r') as settings: 
            lines = settings.readlines()
            self.balance = int(lines[0].split(":")[1].strip())

        pygame.font.init()
        self.font = pygame.font.SysFont("Arial", 80, bold=True)
        self.smallfont = pygame.font.SysFont("Arial",30,bold=True)

    def handle_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not self.isspinning:
                self.spin()

            if event.key == pygame.K_ESCAPE:
                return True
            
            if event.key == pygame.K_UP:
                self.stawka += 10
            if event.key == pygame.K_DOWN:
                self.stawka = max(10, self.stawka - 10) # Minimum to $10
        return False

    def spin(self):
        self.isspinning = True
        self.spintimer = 2
        self.balance -= self.stawka

    def tick(self, dt):
        if self.isspinning == True:
            if self.spintimer > 0:
                self.spintimer -= dt 
                self.result = [random.randint(1, 9), random.randint(1, 9), random.randint(1, 9)]
            else:
                self.isspinning = False

                if self.result[0] == self.result[1] == self.result[2]:
                    self.balance += self.stawka *10
                elif self.result[0] == self.result[1] or self.result[1] == self.result[2] or self.result[0] == self.result[2]:
                    self.balance += self.stawka *3
                #elif self.result[0] <= self.result[1] <= self.result[2]:
                    #self.balance += self.stawka *2

    def draw(self, targetsurface):
        self.surface.fill((40, 40, 40))

        text1 = self.font.render(str(self.result[0]), True, (255, 215, 0))
        text2 = self.font.render(str(self.result[1]), True, (255, 215, 0))
        text3 = self.font.render(str(self.result[2]), True, (255, 215, 0))
        
        text4 = self.font.render("balance: " + str(self.balance) , True, (255, 215, 0))

        text5 = self.smallfont.render("stawka: " +str(self.stawka), True,(255,215,0))

        self.surface.blit(text1, (100, 150))
        self.surface.blit(text2, (230, 150))
        self.surface.blit(text3, (360, 150))
        self.surface.blit(text5,(0,300))
        self.surface.blit(text4, (0, 0))

        targetsurface.blit(self.surface, (self.x, self.y))

    def save_score(self):
        with open('score.txt', 'w') as file:
            file.write(f"balance: {self.balance}\n")


# load settings
with open('settings.txt', 'r') as settings: 
    lines = settings.readlines()
    height = int(lines[0].split(":")[1].strip())
    width = int(lines[1].split(":")[1].strip())

# load balance
with open('score.txt', 'r') as settings: 
    lines = settings.readlines()
    balance = int(lines[0].split(":")[1].strip())

# screen init 
pygame.init()
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Kasynko")

player = Player()
ui = UI()
mapautomaty = []
mapautomaty.append(Automat1(50, 50))

current_menu = None







# main loop
if __name__ ==  "__main__":
    run = True
    clock = pygame.time.Clock()
   
    while run:
        dt = clock.tick(60) / 1000 
        mousex,mousey = pygame.mouse.get_pos()

        #events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                if current_menu is not None:
                    current_menu.save_score()
                run = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_e:
                    if current_menu is not None:
                        balance = current_menu.balance
                        current_menu.save_score()
                        current_menu = None
                    else:
                        interactionzone = player.hitbox.inflate(20, 20)  
                        
                        for automat in mapautomaty:
                            if interactionzone.colliderect(automat.hitbox):
                                current_menu = Automat1Menu(width, height)
                                break

                elif current_menu is not None:
                    should_close = current_menu.handle_events(event)
                    if should_close:
                        balance = current_menu.balance
                        current_menu.save_score()
                        current_menu = None

                if event.key == pygame.K_b:
                    if current_menu is None:
                        if balance > 500:
                            mapautomaty.append(Automat1(mousex,mousey))
                            balance -= 500

        if current_menu is None:
            player.tick()
        else:
            current_menu.tick(dt)
                        
        screen.fill((0, 0, 0))
            
        for automat in mapautomaty:
            automat.draw(screen)    
    
        player.draw(screen)
        
        ui.draw(screen, balance)

        if current_menu is not None:
            current_menu.draw(screen)
        
        pygame.display.update()

    pygame.quit()

#naprawic balans, jak sie wejdzie w automat balans ustawia sie na 1750 