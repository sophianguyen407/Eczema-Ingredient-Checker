from flask import Flask, render_template, request
from openai import OpenAI
from analyzer import analyze_ingredients, recommend_products
import base64
import os

app = Flask(__name__)

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))


def get_ingredients_image(image_file):
    image_bytes = image_file.read()
    image_base64 = base64.b64encode(image_bytes).decode("utf-8")
    mime_type = image_file.mimetype or "image/jpeg"  

    response = client.responses.create(
        model="gpt-5",
        input=[{
                "role": "user",
                "content": [
                    {"type": "input_text", "text": 
                            ("Extract only the skincare ingredient names from this image. "
                            "Return only a clean comma-separated list in lowercase. "   
                            "Do not explain anything.")
                    },
                    {
                        "type": "input_image",
                        "image_url": f"data:{mime_type};base64,{image_base64}"  
                    }
                ]
            }]
    )

    ingredients_text = response.output_text.strip()
    ingredients_text = ingredients_text.replace("\n", ",")
    ingredients_text = ingredients_text.replace("(", "")
    ingredients_text = ingredients_text.replace(")", "")

    ingredients = [
        ingredient.strip().lower()
        for ingredient in ingredients_text.split(",")     
        if ingredient.strip()
    ]

    return ingredients  


def ingredient_text_ver(text_input):   
    text_input = text_input.replace("\n", ",")
    text_input = text_input.replace("(", "")
    text_input = text_input.replace(")", "")

    ingredients = [
        ingredient.strip().lower()
        for ingredient in text_input.split(",")
        if ingredient.strip()
    ]

    return ingredients


@app.route("/", methods=["GET", "POST"])
def results():
    result = None
    recommendations = None
    ingredients_list = None
    checked = False
    error = None
    selected_type = ""
    show_rec_note = False

    if request.method == "POST":
        checked = True
        try:
            selected_type = request.form.get("product_type", "").strip().lower()
            ingredient_text = request.form.get("ingredients", "").strip()
            image = request.files.get("image")

            if not selected_type:
                error = "Please select a product type."

            elif image and image.filename:
                ingredients_list = get_ingredients_image(image)

            elif ingredient_text:
                ingredients_list = ingredient_text_ver(ingredient_text)

            else:
                error = "Please upload an image or paste an ingredient list."

            if ingredients_list:
                result = analyze_ingredients(ingredients_list)

                if result:
                    recommendations = recommend_products(selected_type)

                    if recommendations is None and selected_type == "other":
                        show_rec_note = True

        except Exception as e:
            error = "Error:" + str(e)

    return render_template(
        "index.html",
        result=result,
        recommendations=recommendations,
        ingredients_list=ingredients_list,
        checked=checked,
        error=error,
        selected_type=selected_type,
        show_rec_note=show_rec_note
    )


if __name__ == "__main__":
    app.run(debug=True)