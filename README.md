# Password Evolution (Using a Genetic Algorithm)

A Python-based Genetic Algorithm (GA) designed to evolve a wordlist of potential passwords. It uses crossover and mutation strategies to generate variations from a seed list.

## Features

- **Modular Architecture**: Separated into Configuration, Repository, Genetics, and Engine.
- **Smart Mutation**: Includes capitalization, number appending, leet-speak substitution, and character insertion/deletion.
- **Population Control**: Automatically manages memory by pruning the wordlist size.

##  Project Structure

```text
.
├── main.py              # Entry point
├── config.py            # Configuration losder
├── engine.py            # Evolution loop logic
├── genetics.py          # Crossover and Mutation operators
├── repository.py        # File I/O handling
├── requirements.txt     # Dependencies
└── words.txt            # Generated output (You can replcae it with anything in your mind including know wordlists)
```

## Installation
git clone https://github.com/jaudat150/password_wordlist_evolution
cd password_evolution

## Requirements 
Python 3.8+
No external dependencies

## Usage
1. Use your favourite wordlist instead of words.txt (copy the text inside words.txt or just rename file and replace it).
2. Run the Engine :
```bash
python main.py 
```

3. The script will generate/update words.txt in the root directory.

## Configuration
GA_ITERATIONS :2000 #Number of evolution cycles
GA_MUTATION_RATE :0.3 #Probability of mutation per step
GA_MAX_POPULATION :1000 #Max words kept in memory
LOG_LEVEL :INFO #Logging verbosity

## License 
MIT License 