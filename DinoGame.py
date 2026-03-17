#Import Libraries
import pygame
from random import randint , choice
import neat
import os
import pickle
import math
WINDOW_WIDTH = 800
WINDOW_HIGHT = 400
pygame.init()
pygame.display.set_caption("DinoGame")
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HIGHT))
#Constants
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
GameMusic.set_volume(0.5)
GameMusic.play(loops = -1) # comment this out for no music
DINO_JUMP_SOUND = pygame.mixer.Sound(r"DinoImages\DinoJumpMusic.mp3")
DINO_JUMP_SOUND.set_volume(1)

#Classes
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
        
    def destroy(self, sprite_group):
        if self.rect.right <= 0:
            self.kill()

    def update(self, sprite_group):
        self.x_float -= game_state['current_speed']
        self.rect.left = int(self.x_float) 
        self.destroy(sprite_group)

#Helper Functions
def score(StartTime):
    current_score = (int((pygame.time.get_ticks() - StartTime) / 10))
    score = game_state['FontType'].render(f'Score: {current_score} ', False, "Black")
    score_rect = score.get_rect(midbottom = (400,50))
    game_state["screen"].blit(score, score_rect)
    return current_score

def get_nearest_obstacle(dino, ObstacleGroup):
    nearest = None
    min_distance = float('inf')
    for obstacle in ObstacleGroup:
        distance = obstacle.rect.right - dino.rect.left
        if 0 < distance < min_distance:
            nearest = obstacle
            min_distance = distance
    return nearest

#Training Logic
def evaluate_genomes(genomes, config):
    DinoGroup = pygame.sprite.Group()
    ObstacleGroup = pygame.sprite.Group()
    DecorationGroup = pygame.sprite.Group()
    clock = pygame.time.Clock()
    StartTime = pygame.time.get_ticks()
    current_score = 0
    game_state['screen'].fill("white")
    game_state["current_speed"] = 8
    ObsticalTimer = pygame.USEREVENT + 1
    pygame.time.set_timer(ObsticalTimer, 800)
    SpeedTimer = pygame.USEREVENT + 2
    pygame.time.set_timer(SpeedTimer, 4000)
    

    #Create the surfaces(pictures)
    Sand = pygame.Surface((800,100))
    Sand.fill((240, 220, 130))
    Sky = pygame.Surface((800,400))
    Sky.fill((253, 251, 245))
    
    #Create initial ground tiles
    for n in range(game_state['NUM_OF_TILES']+1):
        DecorationGroup.add(Decoration("Ground", x= n * game_state['GROUND_WIDTH']))
    
    #neat setup
    nn = []
    dinos = []
    ge = []
    for genome_id, genome in genomes:
        network = neat.nn.FeedForwardNetwork.create(genome, config) #Create neural network from genome
        nn.append(network) #Add network to list
        dinos.append(Dino()) #Add/create a dino for each genome
        ge.append(genome) #Add genome to list
        genome.fitness = 0 #Initialize fitness
        
    DinoGroup.add(*dinos) #Add all dinos to sprite group

    while len(dinos) > 0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                    for genome in ge:
                        if genome.fitness is None:
                            genome.fitness = current_score
                    pygame.quit()
                    return
            if event.type == ObsticalTimer:
                ObstacleGroup.add(Obstacle(choice(['Bird', 'Cactus'])))
                DecorationGroup.add(Decoration("Cloud"))
            if event.type == SpeedTimer:
                game_state["current_speed"] += 1
                speed_ratio = game_state["current_speed"]/game_state["starting_speed"]
                new_timer = max(500, int(1500/speed_ratio))
                pygame.time.set_timer(ObsticalTimer, new_timer)

        for id in range(len(dinos)-1, -1 , -1):
            dino = dinos[id]
            nearest = get_nearest_obstacle(dino, ObstacleGroup)
            if nearest:
                horizonalDiffrence = nearest.rect.left - dino.rect.right
                verticalDiffrence = dino.rect.top - nearest.rect.bottom 
                inputs = [
                    horizonalDiffrence/WINDOW_WIDTH,
                    verticalDiffrence/WINDOW_HIGHT
                ]
                outputs = nn[id].activate(inputs)
                action = outputs.index(max(outputs))
                if action == 0:
                    dino.stand()
                    if verticalDiffrence >= 10:
                        ge[id].fitness += 1
                elif action == 1:
                    dino.duck()
                    if 0 < verticalDiffrence < 10:
                        ge[id].fitness += 1
                else:
                    dino.jump()
            else:
                dino.stand()

            ge[id].fitness += 1 * (game_state['current_speed'] / game_state['starting_speed'])
            #Check for collision and remove dinos that collide
            if pygame.sprite.spritecollide(dino, ObstacleGroup, False):
                if len(dinos) < 5:  #To check if the fitness is being assigned correctly
                    print(ge[id].fitness)
                dinos.pop(id)
                nn.pop(id)
                ge.pop(id)
                dino.kill()
        

        #Crating new ground tiles if needed
        ground_tiles = [d for d in DecorationGroup if d.type == "Ground"]
        if ground_tiles:
            rightmost_x = max(t.rect.right for t in ground_tiles)
            if rightmost_x < WINDOW_WIDTH:
                DecorationGroup.add(Decoration("Ground", x=rightmost_x))
        #Redrawing the screen
        game_state['screen'].blit(Sky, (0,0))
        game_state['screen'].blit(Sand,(0,325))
        DecorationGroup.draw(game_state['screen'])
        DecorationGroup.update(DecorationGroup)
        ObstacleGroup.draw(game_state['screen'])
        ObstacleGroup.update()
        DinoGroup.draw(game_state['screen']) 
        DinoGroup.update()
        current_score= score(StartTime)
        pygame.display.update()
        clock.tick(60)

#Main 
if __name__ == '__main__':
    #Initialize Pygame 
    pygame.init()
    pygame.display.set_caption("DinoGame")
    
    
    #Getting NEAT Config
    currDirectory = os.path.dirname(__file__)
    configPath = os.path.join(currDirectory, "config.txt")
    config = neat.Config(neat.DefaultGenome, neat.DefaultReproduction, neat.DefaultSpeciesSet, neat.DefaultStagnation, configPath)
    
    #Create or load population
    population_file = os.path.join(currDirectory, "population.pkl")
    if os.path.exists(population_file):
        print("Loading population from file!")
        with open(population_file, "rb") as f:
            p = pickle.load(f)
    else:
        print("Creating new population!")
        p = neat.Population(config)
    
    #Run NEAT
    p.reporters.reporters.clear()
    p.add_reporter(neat.StdOutReporter(True))
    p.add_reporter(neat.StatisticsReporter())
    winner = p.run(evaluate_genomes, 50) #run for _ generations / get winner genome
    winner_file = os.path.join(currDirectory, "best_genome.pkl")
    with open(winner_file, "wb") as f:
        pickle.dump(winner, f)
        print("Winner genome saved to:", winner_file)
    with open(population_file, "wb") as f:
        pickle.dump(p, f)
        print("Population saved to:", population_file)

    