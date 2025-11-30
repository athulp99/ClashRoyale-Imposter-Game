import os
import random
import json

class Imposter:
    def __init__(self, file_path, names=None):
        """
        file_path: path to JSON file containing {character: hint}
        names: list of players whose files are created
        """
        self.output_dir = os.getcwd()
        self.names = names if names else ["Athul", "Abin", "Alan"]

        self.words = self.load_dictionary(file_path)

    def load_dictionary(self, file_path):
        with open(file_path, "r", encoding="utf-8") as f:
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
            filename = os.path.join(self.output_dir, f"{name}.txt")
            text_to_write = hint if name == imposter_name else character

            with open(filename, "w", encoding="utf-8") as f:
                f.write(text_to_write)
        print('GENERATION Complete')

        return character, imposter_name


if __name__ == "__main__":

    mode = "ClashRoyaleCharacters_NOHINT.json"
    players = ["Athul", "Abin", "Alan"]
    game = Imposter(mode, players)

    character, imposter = game.output_files()

    # print("Character:", character)
    # print("Imposter:", imposter)

    print(f'{random.choice(players)} starts the game...')
