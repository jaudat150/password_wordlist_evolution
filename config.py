from dataclasses import dataclass
import string

@dataclass
class Config:
    # File Settings
    filename: str = "words.txt"
    
    # Evolution Settings
    iterations: int = 2000
    max_population: int = 1000
    crossover_rate: float = 0.7
    mutation_rate: float = 0.3
    max_length: int = 16
    
    # Genetic Material
    letters: str = string.ascii_letters + string.digits + string.punctuation
    
    # Leet Speak Substitutions
    subs: dict = None
    
    def __post_init__(self):
        if self.subs is None:
            self.subs = {
                'a': '@', 'o': '0', 'i': '1',
                'e': '3', 's': '$', 't': '7'
            }

# Global instance for easy import
settings = Config()