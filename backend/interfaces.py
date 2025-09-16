from abc import ABC, abstractmethod
from typing import List

class MelodyGenerationService(ABC):
    @abstractmethod
    def generate_melody(self, seed: str, num_steps: int, max_sequence_length: int, temperature: float) -> List[str]:
        pass

    @abstractmethod
    def save_melody(self, melody: List[str], file_name: str = "mel.mid") -> None:
        pass

class PreprocessingService(ABC):
    @abstractmethod
    def run(self) -> None:
        pass

class TrainingService(ABC):
    @abstractmethod
    def run(self, output_units: int, num_units: list[int], epochs: int, stop_flag, update_plots_callback) -> None:
        pass
