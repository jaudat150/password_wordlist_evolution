import random
import logging
from typing import List
from config import Config  # Import the class directly

logger = logging.getLogger(__name__)

class GeneticOperator:
    def __init__(self, config: Config):
        self.config = config

    def crossover(self, w1: str, w2: str) -> str:
        if len(w1) < 2 or len(w2) < 2:
            return w1

        if random.random() > self.config.crossover_rate:
            return w1

        point = random.randint(1, min(len(w1), len(w2)) - 1)
        return w1[:point] + w2[point:]

    def mutate(self, word: str) -> str:
        mutation_type = random.choice([
            "replace", "append_number", "capitalize",
            "substitute", "insert", "delete"
        ])

        word_list = list(word)

        if mutation_type == "replace" and word_list:
            i = random.randint(0, len(word_list) - 1)
            word_list[i] = random.choice(self.config.letters)

        elif mutation_type == "append_number":
            return word + str(random.randint(0, 9999))

        elif mutation_type == "capitalize":
            return word.capitalize()

        elif mutation_type == "substitute":
            return ''.join(self.config.subs.get(c.lower(), c) for c in word)

        elif mutation_type == "insert":
            if len(word_list) < self.config.max_length:
                pos = random.randint(0, len(word_list))
                word_list.insert(pos, random.choice(self.config.letters))

        elif mutation_type == "delete":
            if len(word_list) > 1:
                word_list.pop(random.randint(0, len(word_list) - 1))

        return "".join(word_list)