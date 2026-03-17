from DinoGame import evaluate_genomes
import neat
import os
import pickle


    
if __name__ == '__main__':
    #Getting NEAT Config
    currDirectory = os.path.dirname(__file__)
    configPath = os.path.join(currDirectory, "config.txt")
    config = neat.Config(neat.DefaultGenome, neat.DefaultReproduction, neat.DefaultSpeciesSet, neat.DefaultStagnation, configPath)
    
    
    winner_file = os.path.join(currDirectory, "best_genome.pkl")

    with open(winner_file, "rb") as f:
        winner = pickle.load(f)
    print("Loaded winner with fitness:", winner.fitness)
    winner_population = [(0, winner)]  # 0 is just a fake genome ID

    # Run evaluate_genomes with only the winner
    evaluate_genomes(winner_population, config)
    