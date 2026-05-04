import copy

# ==============================
#  Singleton Pattern (Model)
# ==============================

class ModelSingleton:
    __instance = None

    def __init__(self):
        if ModelSingleton.__instance is not None:
            raise Exception("This class is a singleton!")
        else:
            print("Loading ML Model...")
            self.model_name = "Emotion Model"
            ModelSingleton.__instance = self

    @staticmethod
    def get_instance():
        if ModelSingleton.__instance is None:
            ModelSingleton()
        return ModelSingleton.__instance

    def predict(self, features):
        # Dummy prediction (simulate ML)
        return "Happy"


# ==============================
# Factory Pattern (Models)
# ==============================

class BaseModel:
    def predict(self, features):
        pass


class CNNModel(BaseModel):
    def predict(self, features):
        return "Predicted by CNN: Happy"


class RNNModel(BaseModel):
    def predict(self, features):
        return "Predicted by RNN: Sad"


class ModelFactory:
    @staticmethod
    def create_model(model_type):
        if model_type == "CNN":
            return CNNModel()
        elif model_type == "RNN":
            return RNNModel()
        else:
            raise ValueError("Unknown model type")


# ==============================
#  Prototype Pattern (Audio)
# ==============================

class AudioData:
    def __init__(self, data, sample_rate):
        self.data = data
        self.sample_rate = sample_rate

    def clone(self):
        return copy.deepcopy(self)

    def process(self):
        print("Processing audio...")
        return [0.1, 0.2, 0.3]  # dummy MFCC features


# ==============================
#  Main Application
# ==============================

def main():
    print("=== Emotion Voice Detection System ===")

    #  Prototype usage
    original_audio = AudioData("raw_audio_signal", 22050)
    processed_audio = original_audio.process()

    cloned_audio = original_audio.clone()
    print("Audio cloned successfully")

    #  Singleton usage
    model_singleton = ModelSingleton.get_instance()
    result1 = model_singleton.predict(processed_audio)
    print("Singleton Prediction:", result1)

    #  Factory usage
    model = ModelFactory.create_model("CNN")
    result2 = model.predict(processed_audio)
    print("Factory Prediction:", result2)


if __name__ == "__main__":
    main()