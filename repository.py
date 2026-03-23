import os
import logging
from typing import List
from config import settings

logger = logging.getLogger(__name__)

class WordlistRepository:
    def __init__(self, filename: str):
        self.filename = filename

    def initialize(self):
        """Creates the file with default seeds if it doesn't exist."""
        if not os.path.exists(self.filename):
            defaults = ["password\n", "admin\n", "welcome\n", "letmein\n", "qwerty\n"]
            with open(self.filename, "w") as f:
                f.writelines(defaults)
            logger.info(f"Initialized new wordlist at {self.filename}")

    def load(self) -> List[str]:
        """Loads all words from the file."""
        try:
            with open(self.filename, 'r') as f:
                return [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            self.initialize()
            return self.load()

    def save(self, word: str):
        """Appends a single word to the file."""
        with open(self.filename, 'a') as f:
            f.write(word + '\n')

    def prune(self, population: List[str], max_size: int) -> List[str]:
        """Randomly reduces population if it exceeds max size."""
        if len(population) > max_size:
            import random
            logger.debug(f"Pruning population from {len(population)} to {max_size}")
            return random.sample(population, max_size)
        return population