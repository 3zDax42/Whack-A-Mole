import pygame
import random
pygame.init()
Game_Screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("Whack-A-Mole")
Clock = pygame.time.Clock()

Game_On = True
Mouse_Pos_X = 0
Mouse_Pos_Y = 0

Font = pygame.font.SysFont(None, 48)
Score = 0

class Mole:
    def __init__(self, X_Pos, Y_Pos):
        self.X_Pos = X_Pos
        self.Y_Pos = Y_Pos
        self.Color = ((X_Pos%100), (Y_Pos%100), 100)
        self.Drawing = False
        self.Outline = False
        self.Ticker = 0
        self.Mole = False
    def Clicked_On(self):
        if ((Mouse_Pos_X - self.X_Pos)**2 + (Mouse_Pos_Y - self.Y_Pos)**2 <= 50**2) and self.Drawing:
            if self.Outline == False:
                if self.Mole == False:
                    self.Ticker = 0
                    self.Outline = True
                    return 1
                else:
                    self.Ticker = 0
                    self.Outline = True
                    return -1
            else: return 0
        else: return 0
    def Loop_Updates(self):
        self.Ticker += 1
        if self.Drawing and self.Ticker >= 50:
            self.Drawing = False
            self.Outline = False
            self.Ticker = 0
        elif self.Drawing == False and self.Ticker >= random.randrange(100000):
            if random.randrange(100) == 50:
                self.Mole = True
            self.Drawing = True
            self.Ticker = 0
    def Draw(self):
        if self.Drawing:
            if self.Mole:
                pygame.draw.circle(Game_Screen, (0, 0, 0), (self.X_Pos, self.Y_Pos), 50)
                pygame.draw.circle(Game_Screen, (250, 250, 250), (self.X_Pos, self.Y_Pos), 25)
                pygame.draw.circle(Game_Screen, (0, 0, 0), (self.X_Pos, self.Y_Pos), 10)
            else:
                pygame.draw.circle(Game_Screen, (self.Color), (self.X_Pos, self.Y_Pos), 50)
        if self.Outline:
            pygame.draw.circle(Game_Screen, (100, 100, 100), (self.X_Pos, self.Y_Pos), 50, 2)

Mole_List = []
for i in range(5):
    for j in range(5):
        Mole_List.append(Mole(100 + 150*i, 100 + 150*j))


while Game_On:
    Clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Game_On = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            Mouse_Pos_X, Mouse_Pos_Y = pygame.mouse.get_pos()
            for i in range(len(Mole_List)):
                Score += Mole_List[i].Clicked_On()
                
    # Update section --
    for i in range(len(Mole_List)):
        Mole_List[i].Loop_Updates()


    #Draw section --
    Game_Screen.fill((20, 20, 20))
    for i in range(len(Mole_List)):
        Mole_List[i].Draw()


    Score_Text = Font.render("Score: " + str(Score), True, (255, 255, 255))
    Game_Screen.blit(Score_Text, (20, 20))

    pygame.display.flip()
pygame.quit()
