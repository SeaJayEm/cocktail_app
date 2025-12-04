# cocktail_api.py

import requests

BASE_URL = "https://www.thecocktaildb.com/api/json/v1/1"

def get_cocktail(name):
    url = f"{BASE_URL}/search.php"
    params = {"s": name}
    r = requests.get(url, params=params)

    if r.status_code != 200:
        raise Exception("Erreur API", r.text)

    data = r.json().get("drinks")
    if data is None:
        return None

    drink = data[0]  # premier résultat

    # --- Extraction ingrédients ---
    ingredients = []
    for i in range(1, 16):
        ing = drink.get(f"strIngredient{i}")
        meas = drink.get(f"strMeasure{i}")
        if ing:
            ingredients.append({
                "ingredient": ing.strip(),
                "measure": (meas or "").strip()
            })

    # --- Instructions multilingues ---
    instructions = {
        "en": drink.get("strInstructions"),
        "fr": drink.get("strInstructionsFR"),
        "es": drink.get("strInstructionsES"),
        "de": drink.get("strInstructionsDE"),
        "it": drink.get("strInstructionsIT"),
    }

    return {
        "name": drink.get("strDrink"),
        "image": drink.get("strDrinkThumb"),
        "glass": drink.get("strGlass"),
        "ingredients": ingredients,
        "instructions": instructions
    }
