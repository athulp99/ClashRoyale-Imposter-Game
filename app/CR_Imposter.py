import json
import random
from pathlib import Path


def get_project_root() -> Path:
    return Path(__file__).resolve().parents[1]


def get_output_dir() -> Path:
    output_dir = get_project_root() / "output"
    output_dir.mkdir(exist_ok=True)
    return output_dir


def load_dictionary(filename: str) -> dict[str, str]:
    json_path = Path(__file__).resolve().parent / filename
    with json_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def choose_character(words: dict[str, str]) -> tuple[str, str]:
    character = random.choice(list(words.keys()))
    hint = words[character]
    return character, hint


def choose_imposter(players: list[str]) -> str:
    return random.choice(players)


def write_outputs(character: str, hint: str, imposter: str, players: list[str], output_dir: Path):
    for name in players:
        file_path = output_dir / f"{name}.txt"
        content = hint if name == imposter else character
        file_path.write_text(content, encoding="utf-8")

    print("GENERATION complete")


def main():
    players = ["Athul", "Abin", "Alan"]
    dictionary_file = "ClashRoyaleCharacters_NOHINT.json"

    words = load_dictionary(dictionary_file)
    character, hint = choose_character(words)
    imposter = choose_imposter(players)

    write_outputs(character, hint, imposter, players, get_output_dir())

    print(f"{random.choice(players)} starts the game...")


if __name__ == "__main__":
    main()
