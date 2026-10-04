# DinoGame With NEAT 🦖

## About
#### This project replicates the famous Chrome Dino Game with a twist! I used NEAT, an algorithm inspired by evolution to train neural networks to play the game by itself. Ultimately, after about 250 generations, I found a winner genome that is able to play the game until the continuously growing difficulty made it impossible to survive.

## Preview
![Demo](DinoImages/demo.gif)

## Features
- Playable Chrome Dino Game for users
- Ability to train your own dinos from scratch
- Continue to train population from a previous state
- Save the winner genome that is performing the best
- Track population progression over generations
- Modify config to train the population differently

## How to Install and Run

### Prerequisites
- Python 3.x
- pip

### Installation
1. Clone the repository
```bash
git clone https://github.com/Hitarth1000/chrome-dino-neat.git
```
2. Install dependencies
```bash
pip install -r requirements.txt
```
### Run
```bash
python DinoGame.py
```
## Technologies Used
- Python
- Pygame
- NEAT-Python

## Future Improvements
- ⬜ Add a graph displaying fitness score over generations
- ⬜ Add a leaderboard to track best genomes
- ⬜ Improve obstacle variety and difficulty scaling
- ⬜ Fix the jump timing so dinos can survive at higher speeds
