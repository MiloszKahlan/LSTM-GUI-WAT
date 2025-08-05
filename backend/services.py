from .interfaces import MelodyGenerationService
from .melodygenerator import MelodyGenerator, SEQUENCE_LENGTH
from .interfaces import PreprocessingService
from .preprocess import main as preprocessMain
from .interfaces import TrainingService
from .train import train as trainMain

class DefaultMelodyService(MelodyGenerationService):
    def __init__(self):
        self.generator = MelodyGenerator()

    def generate_melody(self, seed, num_steps, max_sequence_length=SEQUENCE_LENGTH, temperature=0.5):
        return self.generator.generate_melody(seed, num_steps, max_sequence_length, temperature)

    def save_melody(self, melody, file_name="mel.mid"):
        self.generator.save_melody(melody, file_name=file_name)

class DefaultPreprocessingService(PreprocessingService):
    def run(self):
        preprocessMain()
        
class DefaultTrainingService(TrainingService):
    def run(self, output_units, num_units, epochs, stop_flag, update_plots_callback):
        trainMain(
            output_units=output_units,
            num_units=num_units,
            epochs=epochs,
            stop_flag=stop_flag,
            update_plots_callback=update_plots_callback
        )
