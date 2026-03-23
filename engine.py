import logging
import random
from typing import List
from config import Config  # Import the class directly
from repository import WordlistRepository
from genetics import GeneticOperator

logger = logging.getLogger(__name__)

class EvolutionEngine:
    def __init__(self, repo: WordlistRepository, genetics: GeneticOperator, config: Config):
        self.repo = repo
        self.genetics = genetics
        self.config = config
        self.population: List[str] = []

    def run(self):
        logger.info("Starting GA wordlist evolution...")
        self.population = self.repo.load()

        for i in range(self.config.iterations):
            child = self._evolve_step()

            if child and child not in self.population:
                logger.info(f"[{i}] {child}")
                self.repo.save(child)
                self.population.append(child)

            self.population = self.repo.prune(self.population, self.config.max_population)

        logger.info("Evolution complete.")

    def _evolve_step(self) -> str:
        if len(self.population) < 2:
            return ""
            
        w1, w2 = random.sample(self.population, 2)
        child = self.genetics.crossover(w1, w2)

        if random.random() < self.config.mutation_rate:
            child = self.genetics.mutate(child)

        return child