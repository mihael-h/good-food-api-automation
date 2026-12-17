from model.ChanelType import ChanelType
from model.Recipe import Recipe
from helper.Constants import HTML_EMAIL_STYLES, HTML_IMAGE_STYLE, HTML_IMAGE_ONLY_CSS


def __get_ingredients_html(ingredients):
    ingredients = [f"<li>{x}</li>" for x in ingredients]
    ingredients_html = str()
    for ingredient in ingredients:
        ingredients_html += ingredient

    return  ingredients_html

def __get_instructions_html(steps: dict):
    instructions = [f"<li>{x}</li>" for x in steps.values()]
    instructions_html = str()
    for instruction in instructions:
        instructions_html += instruction

    return instructions_html



def __get_html_body(recipe: Recipe) -> str:
    return f""" 
        <body>
            <main>
              <div>
                <img src="{recipe.image_src}" alt="omelette">
              </div>
              <section>
                <div>
                  <h1>{recipe.name}</h1>
                  <p> {recipe.description}</p>
                </div>
                <div class="preparation-time">
                  <h2>Preparation time</h2>
                  <ul>
                <li><span>Total: </span>{recipe.time_to_cook.cook if not None else 'Not specified' }</li>
                <li><span>Preparation: </span>{recipe.time_to_cook.prep}</li>
                <li><span>Hint: </span>{recipe.time_to_cook.timing_hint if not None else 'Not specified'}</li>
                <li><span>Portions: </span>{recipe.portions if not None else 'Not specified'}</li>
                  </ul>
                </div>
              </section>
              <section>
                <h2>Ingredients</h2>
                <ul>
                    {__get_ingredients_html(recipe.ingredients)}
                </ul>
              </section>
              <hr>
              <section>
                <h2>Instructions</h2>
                <ol>
                    {__get_instructions_html(recipe.steps)}
                </ol>
              </section>
              <hr>
              <section>
                <h2>Nutrition</h2>
                <p>The table below shows nutritional values per serving without the additional fillings.</p>
                 <table width="100%" style="border-collapse: collapse; margin: 1rem 0; color: hsl(30, 10%, 34%); font-family: Arial, sans-serif;">
                <tr style="border-bottom: 1px solid hsl(30, 18%, 87%);">
                  <th style="padding: 8px; text-align: left; font-family: Arial, sans-serif;">Calories</th>
                  <td style="padding: 8px; text-align: right; color: hsl(14, 45%, 36%); font-weight: 700;">{recipe.nutrition.kcal}Kcal</td>
                </tr>
                <tr style="border-bottom: 1px solid hsl(30, 18%, 87%);">
                  <th style="padding: 8px; text-align: left; font-family: Arial, sans-serif;">Carbs</th>
                  <td style="padding: 8px; text-align: right; color: hsl(14, 45%, 36%); font-weight: 700;">{recipe.nutrition.carbs}</td>
                </tr>
                <tr style="border-bottom: 1px solid hsl(30, 18%, 87%);">
                  <th style="padding: 8px; text-align: left; font-family: Arial, sans-serif;">Protein</th>
                  <td style="padding: 8px; text-align: right; color: hsl(14, 45%, 36%); font-weight: 700;">{recipe.nutrition.protein}</td>
                </tr>
                <tr style="border-bottom: 1px solid hsl(30, 18%, 87%);">
                  <th style="padding: 8px; text-align: left; font-family: Arial, sans-serif;">Fat</th>
                  <td style="padding: 8px; text-align: right; color: hsl(14, 45%, 36%); font-weight: 700;">{recipe.nutrition.fat}</td>
                </tr>
              </table>
              </section>
            </main>
          <body>"""


def __get_html_body_image(recipe: Recipe) -> str:
    return f""" 
        <body>
            <main>
              <div>
                <img src="{recipe.image_src}" alt="omelette">
              </div>
              <section>
                <div>
                  <h1>{recipe.name}</h1>
                  <p> {recipe.description}</p>
                </div>
                <div class="preparation-time">
                  <h2>Preparation time</h2>
                  <ul>
                <li><span>Total: </span>{recipe.time_to_cook.cook if not None else 'Not specified' }</li>
                <li><span>Preparation: </span>{recipe.time_to_cook.prep}</li>
                <li><span>Hint: </span>{recipe.time_to_cook.timing_hint if not None else 'Not specified'}</li>
                <li><span>Portions: </span>{recipe.portions if not None else 'Not specified'}</li>
                  </ul>
                </div>
              </section>
              <section>
                <h2>Ingredients</h2>
                <ul>
                    {__get_ingredients_html(recipe.ingredients)}
                </ul>
              </section>
              <hr>
              <section>
                <h2>Instructions</h2>
                <ol>
                    {__get_instructions_html(recipe.steps)}
                </ol>
              </section>
              <hr>
              <section>
                <h2>Nutrition</h2>
                <p>The table below shows nutritional values per serving without the additional fillings.</p>
                 <table>
                <tr>
                  <th >Calories</th>
                  <td >{recipe.nutrition.kcal}Kcal</td>
                </tr>
                <tr>
                  <th>Carbs</th>
                  <td>{recipe.nutrition.carbs}</td>
                </tr>
                <tr>
                  <th >Protein</th>
                  <td >{recipe.nutrition.protein}</td>
                </tr>
                <tr >
                  <th>Fat</th>
                  <td>{recipe.nutrition.fat}</td>
                </tr>
              </table>
              </section>
            </main>
          <body>"""

def __get_html_image_only(url: str):
    return f"""
    <body> 
      <div class="image-container"> 
        <img src="{url}" > 
      </div> 
    </body> 
    """

def construct_html(recipe: Recipe, chanel_type: ChanelType, url = None):
    if chanel_type == ChanelType.DISCORD:
        return """
            <html>
                <head>
                </head>"""  + __get_html_body_image(recipe) + """</html> """, HTML_IMAGE_STYLE

    elif chanel_type == ChanelType.EMAIL_IMAGE_ONLY:
        return f"""
        <html>
            <head>
            <style>
                {HTML_IMAGE_ONLY_CSS}
            </style>
            </head>""" + __get_html_image_only(url) + """</html> """

    elif chanel_type == ChanelType.EMAIL_HTML:
        return (f"""
        <html>
            <head>
                {HTML_EMAIL_STYLES}
            </head>"""
                + __get_html_body(recipe) +
                "</html> ")