

class AuthorRecipiesPage:

    def __init__(self, name: str, image: str, position: str, biography: str, pages: int, current_page: int, recipes: list):
        self.name = name
        self.image = image
        self.position = position
        self.biography = biography
        self.pages = pages
        self.current_page = current_page
        self.recipes = recipes
