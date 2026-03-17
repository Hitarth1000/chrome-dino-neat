#Import Libraries
import pygame
from random import randint , choice
import math
#Constants
WINDOW_WIDTH = 800
WINDOW_HIGHT = 400
pygame.init()
pygame.display.set_caption("DinoGame")
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HIGHT))
GROUND = pygame.image.load(r"DinoImages\Ground.png").convert_alpha()
GROUND_WIDTH = GROUND.get_width()
NUM_OF_TILES = math.ceil((WINDOW_WIDTH / GROUND_WIDTH))

#Globals
game_state = {'current_speed': 8 , "StartTime": 0 , "FontType" : pygame.font.Font(None, size = 40), 'screen' : screen, 'starting_speed' : 8, 'NUM_OF_TILES' : NUM_OF_TILES, 'GROUND_WIDTH' : GROUND_WIDTH}

#Image Constants
DINO_L = pygame.transform.scale(pygame.image.load(r"DinoImages\TrexLRun.png").convert_alpha(), (55,55))
DINO_R = pygame.transform.scale(pygame.image.load(r"DinoImages\TrexRRun.png").convert_alpha(), (55,55))
DINO_L_DUCK = pygame.transform.scale(pygame.image.load(r"DinoImages\TrexLDuck.png").convert_alpha(), (55,50))
DINO_R_DUCK = pygame.transform.scale(pygame.image.load(r"DinoImages\TrexRDuck.png").convert_alpha(), (55,50))
DINO_JUMP = pygame.transform.scale(pygame.image.load(r"DinoImages\TrexJump.png").convert_alpha(), (55,55))
BIRD_UP = pygame.transform.scale(pygame.image.load(r"DinoImages\EnemyU.png").convert_alpha(), (60,60))
BIRD_DOWN = pygame.transform.scale(pygame.image.load(r"DinoImages\EnemyD.png").convert_alpha(), (60,60))
CSMALL1 = pygame.transform.scale(pygame.image.load(r"DinoImages\CSmall1.png").convert_alpha(),(45,50))
CSMALL2 = pygame.transform.scale(pygame.image.load(r"DinoImages\CSmall2.png").convert_alpha(),(45,50))
CSMALL3 = pygame.transform.scale(pygame.image.load(r"DinoImages\CSmall3.png").convert_alpha(),(45,50))
CBIG1 = pygame.transform.scale(pygame.image.load(r"DinoImages\CBig1.png").convert_alpha(),(60,65))
CBIG2 = pygame.transform.scale(pygame.image.load(r"DinoImages\CBig2.png").convert_alpha(),(60,65))
CBIG3 = pygame.transform.scale(pygame.image.load(r"DinoImages\CBig3.png").convert_alpha(),(60,65))
CLOUD = pygame.transform.scale(pygame.image.load(r"DinoImages\Cloud.png").convert_alpha(),(85,50))

#Sound Effects
GameMusic = pygame.mixer.Sound(r"DinoImages\GameMusic.mp3")
GameMusic.set_volume(0.1)
GameMusic.play(loops = -1) # comment this out for no music
DINO_JUMP_SOUND = pygame.mixer.Sound(r"DinoImages\DinoJumpMusic.mp3")
DINO_JUMP_SOUND.set_volume(1)
class Dino(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.dino_index = 0
        self.dino_frame = [DINO_L, DINO_R]
        self.dino_duck_frame = [DINO_L_DUCK, DINO_R_DUCK]    
        self.image = self.dino_frame[self.dino_index]
        self.rect = self.image.get_rect(midbottom = (40,330)) 
        self.gravity = 0
        self.dino_jump_sound = DINO_JUMP_SOUND
        self.factor = 1

    def jump(self):
        if self.rect.bottom >= 330:
            self.gravity = -15 * self.factor
            self.dino_jump_sound.play()

    def apply_gravity(self):
        self.image = self.dino_frame[int(self.dino_index)]
        self.factor = 1 + (game_state["current_speed"] / (game_state["starting_speed"] * 10))
        self.gravity += 1 *  self.factor 
        self.rect.bottom += self.gravity
        if self.rect.bottom >= 330:
            self.rect.bottom = 330
            self.gravity = 0

    def duck(self):
        if self.rect.bottom >= 330:
            self.image = self.dino_duck_frame[int(self.dino_index)]
            self.rect.height = 50

    def stand(self):
        if self.rect.bottom == 330:
            self.image = self.dino_frame[int(self.dino_index)]
            self.rect.height = 55

    def update(self):
        self.apply_gravity()
        self.dino_index += 0.1
        if self.dino_index >= 2: 
            self.dino_index = 0

        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] or keys[pygame.K_UP]:
            self.jump()
        if keys[pygame.K_DOWN] or keys[pygame.K_LSHIFT]:
            self.duck()
        else:
            self.stand()

class Obstacle(pygame.sprite.Sprite):
    def __init__(self,type):
        super().__init__()
        self.type = type
        if self.type == 'Bird': 
            self.frames = [BIRD_UP, BIRD_DOWN]
            self.index = 0
            self.image = self.frames[self.index]
            y_pos = randint(240,279)
        else:
            self.image = choice([CSMALL1,CSMALL2,CSMALL3,CBIG1,CBIG2,CBIG3])
            y_pos = 330
        x_pos = randint(1300,1400)
        self.x_float = float(x_pos)
        self.rect = self.image.get_rect(bottomleft = (int(self.x_float), y_pos))
        
    def obstacle_animation(self):
        if self.type == 'Bird':
            self.index +=0.1
            if self.index >= len(self.frames): 
                self.index = 0
            self.image = self.frames[int(self.index)]
        
    def destroy(self):
        if self.rect.right <= -10:
            self.kill()

    def update(self):
        self.obstacle_animation()
        self.destroy()
        self.x_float -= game_state['current_speed']
        self.rect.left = int(self.x_float)

class Decoration(pygame.sprite.Sprite):
    def __init__(self, type, x = 0, y = 332):
        super().__init__()
        if type == "Cloud":
            x = randint(900,1800)
            y = randint(100,200)
            self.image = CLOUD
        else:
            self.image = GROUND
        self.type = type
        self.x_float = float(x)
        self.rect = self.image.get_rect(bottomleft = (int(self.x_float), y))
 
    def destroy(self):
        if self.rect.right <= 0: 
            self.kill()

    def update(self):
        self.x_float -= game_state['current_speed']
        self.rect.left = int(self.x_float) 
        self.destroy()
    
def Collisions():
    if pygame.sprite.spritecollide(dino.sprite,ObstacleGroup,False):
        ObstacleGroup.empty()
        return False
    else: return True

def Score():
    CurrentScore = (int(pygame.time.get_ticks() / 10)) - StartTime
    Score = FontType.render(f'Score: {CurrentScore} ', False, "black")
    ScoreRect = Score.get_rect(midbottom = (400,50))
    screen.blit(Score, ScoreRect)
    return CurrentScore


screen.fill("white")
clock = pygame.time.Clock()
FontType = pygame.font.Font(size = 40)
GameIsActive = False
StartTime = 0
PreviousScore = 0
ObsticalTimer = pygame.USEREVENT + 1
pygame.time.set_timer(ObsticalTimer, 1000)
SpeedTimer = pygame.USEREVENT + 2
pygame.time.set_timer(SpeedTimer, 5000)


#Create/import the surfaces(pictures)
TitleDino = pygame.transform.scale(pygame.image.load("DinoImages\TrexLRun.png").convert_alpha(), (125,125))
Title = FontType.render(f'The Chrome Dino Game', False, "black")
StartGameMessage = FontType.render(f'Press Enter To Play', False, "black")
Sand = pygame.Surface((800,100))
Sand.fill((240, 220, 130))
Sky = pygame.Surface((800,400))
Sky.fill((253, 251, 245))

#Rects
TitleDinoRect = TitleDino.get_rect(midbottom = (400,250))
TitleRect = Title.get_rect(midbottom = (400, 60))
StartGameMessageRect = StartGameMessage.get_rect(midbottom = (400, 320))

dino = pygame.sprite.GroupSingle()
dino.add(Dino())

ObstacleGroup = pygame.sprite.Group()

DecorationGroup = pygame.sprite.Group()

DecorationGroup.add(Decoration("Ground", x= 0))
DecorationGroup.add(Decoration("Ground", x = 640))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        elif GameIsActive == False:
            if (event.type == pygame.MOUSEBUTTONDOWN):
                GameIsActive = True
                StartTime = int(pygame.time.get_ticks() / 10)
            if (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE):
                GameIsActive = True
                StartTime = int(pygame.time.get_ticks() / 10)
                if not dino:
                    dino.add(Dino())
                DecorationGroup.add(Decoration("Ground", x= 0))
                DecorationGroup.add(Decoration("Ground", x = 640))
        if event.type == ObsticalTimer and GameIsActive:
            ObstacleGroup.add(Obstacle(choice(['Bird', 'Cactus', 'Bird', 'Cactus'])))
            DecorationGroup.add(Decoration("Cloud", 0, 0 ))
        if event.type == SpeedTimer and GameIsActive:
            game_state["current_speed"] += 2

    if GameIsActive:
        ground_tiles = [d for d in DecorationGroup if d.type == "Ground"]
        if ground_tiles:
            rightmost_x = max(t.rect.right for t in ground_tiles)
            if rightmost_x < WINDOW_WIDTH:
                DecorationGroup.add(Decoration("Ground", x=rightmost_x))
        screen.blit(Sky, (0,0))
        screen.blit(Sand,(0,325))
        DecorationGroup.draw(screen)
        DecorationGroup.update()
        ObstacleGroup.draw(screen)
        ObstacleGroup.update()
        dino.draw(screen) 
        dino.update()
        GameIsActive = Collisions()
        PreviousScore= Score()

    else:
        screen.fill((253, 251, 245))
        screen.blit(TitleDino, TitleDinoRect)
        screen.blit(Title, TitleRect)
        if PreviousScore == 0:
            screen.blit(StartGameMessage, StartGameMessageRect)
        else:
            DecorationGroup.empty()
            dino.empty()
            #dino.add(Dino())
            PreviousGameScore = FontType.render(f'Previous Score {PreviousScore}', False, "black")
            PreviousGameScoreRect = PreviousGameScore.get_rect(midbottom = (400, 320))
            screen.blit(PreviousGameScore, PreviousGameScoreRect)
            game_state["current_speed"] = 8
            

    pygame.display.update()
    clock.tick(60)