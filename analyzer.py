import json
from normalize import normalize_ingredient

with open("ingredients.json", "r") as f:
    ingredientdata = json.load(f)
with open("products.json", "r") as f:
    productdata = json.load(f)

producttype = {"cleanser", "toner", "moisturizer", "sunscreen"}

def analyze_ingredients(ingredients):
    riskyingre = []
    for ingredient in ingredients:
        normalized = normalize_ingredient(ingredient)

        if normalized in ingredientdata:
            riskyingre.append({"ingredient": normalized, "risk": ingredientdata[normalized]["risk"], "reason": ingredientdata[normalized]["reason"]})
    return riskyingre


def recommend_products(product_type):
    if product_type not in producttype:
        return None

    productoptions = productdata.get(product_type, {})
    return {
        "affordable": productoptions.get("affordable", {}),
        "high_end": productoptions.get("high-end", {})
    }