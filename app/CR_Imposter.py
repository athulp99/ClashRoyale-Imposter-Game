import random
import json
from pathlib import Path

def get_output_directory():
    project_root = Path(__file__).resolve().parents[1]
    output_dir = project_root / "output"
    output_dir.mkdir(exist_ok=True)
    return output_dir


class Imposter:
    def __init__(self, file_path, names=None):
        self.output_dir = get_output_directory()
        self.names = names if names else ["Athul", "Abin", "Alan"]
        self.words = self.load_dictionary(file_path)

    def load_dictionary(self, file_path):
        json_path = Path(__file__).resolve().parent / file_path
        with json_path.open("r", encoding="utf-8") as f:
            return json.load(f)

    def get_random_character(self):
        return random.choice(list(self.words.keys()))

    def pick_imposter(self):
        return random.choice(self.names)

    def output_files(self):
        character = self.get_random_character()
        hint = self.words[character]
        imposter_name = self.pick_imposter()

        for name in self.names:
            filename = self.output_dir / f"{name}.txt"
            text_to_write = hint if name == imposter_name else character

            with filename.open("w", encoding="utf-8") as f:
                f.write(text_to_write)

        print("GENERATION Complete")
        return character, imposter_name


if __name__ == "__main__":
    mode = "ClashRoyaleCharacters_NOHINT.json"
    players = ["Athul", "Abin", "Alan"]
    game = Imposter(mode, players)

    character, imposter = game.output_files()
    print(f"{random.choice(players)} starts the game...")
