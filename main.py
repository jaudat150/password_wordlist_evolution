import logging
from config import settings
from repository import WordlistRepository
from genetics import GeneticOperator
from engine import EvolutionEngine

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

def main():
    setup_logging()
    
    # Initialize Components
    repo = WordlistRepository(settings.filename)
    repo.initialize() # Ensure file exists
    
    genetics = GeneticOperator(settings)
    engine = EvolutionEngine(repo, genetics, settings)
    
    # Run
    engine.run()

if __name__ == "__main__":
    main()