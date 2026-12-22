import json
from html import escape
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def load_data(file_path):


    """
    Load json data from a file and return it as Python objects
    """
    with open(file_path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def serialize_animal(animal_obj):


    """
    Convert an animal dictionary into an HTML list item.
    """
    output = ''
    output += '<li class="cards__item">'
    output += f'<h2 class="card__title">{escape(str(animal_obj.get("name", "Unknown")))}</h2>'
    output += '<div class="card__text">'
    output += f'Diet: {escape(str(animal_obj.get("characteristics", {}).get("diet", "Unknown")))}<br>'
    output += f'Location: {escape(str((animal_obj.get("locations") or ["Unknown"])[0]))}<br>'
    animal_type = animal_obj.get("characteristics", {}).get("type")
    if animal_type:
        output += f'Type: {escape(str(animal_type))}'
    output += '</div>'
    output += '</li>'
    return output


def main():
    animals_data = load_data(BASE_DIR / "animals_data.json")
    template = (BASE_DIR / "animals_template.html").read_text(encoding="utf-8")

    animals_info = ''
    for animal_obj in animals_data:
        animals_info += serialize_animal(animal_obj)

    new_html = template.replace("__REPLACE_ANIMALS_INFO__", animals_info)

    with open(BASE_DIR / "animals.html", "w", encoding="utf-8") as f:
        f.write(new_html)


if __name__ == "__main__":
    main()
