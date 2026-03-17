from DinoGame import evaluate_genomes
import neat
import os
import pickle


    
if __name__ == '__main__':
    #Getting NEAT Config
    currDirectory = os.path.dirname(__file__)
    configPath = os.path.join(currDirectory, "config.txt")
    config = neat.Config(neat.DefaultGenome, neat.DefaultReproduction, neat.DefaultSpeciesSet, neat.DefaultStagnation, configPath)
    
    
    population_file = os.path.join(currDirectory, "population.pkl")
    if os.path.exists(population_file):
        print("Loading population from file!")
        with open(population_file, "rb") as f:
            p = pickle.load(f)
    else:
        print("Creating new population!")
        p = neat.Population(config)


    # Run evaluate_genomes with population
    p.run(evaluate_genomes, 50)

    with open(population_file, "wb") as f:
        pickle.dump(p, f)
        print("Population saved to:", population_file)
    