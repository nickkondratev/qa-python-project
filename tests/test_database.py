from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class TestDatabase:
    """Тесты класса Database"""

    def test_available_buns_returns_three_buns(self):
        database = Database()
        buns = database.available_buns()
        assert len(buns) == 3

    def test_available_ingredients_returns_six_ingredients(self):
        database = Database()
        ingredients = database.available_ingredients()
        assert len(ingredients) == 6

    def test_first_bun_is_black_bun(self):
        database = Database()
        buns = database.available_buns()
        assert buns[0].get_name() == "black bun"
        assert buns[0].get_price() == 100

    def test_ingredients_contain_sauce_and_filling(self):
        database = Database()
        ingredients = database.available_ingredients()
        types = [ing.get_type() for ing in ingredients]
        assert INGREDIENT_TYPE_SAUCE in types
        assert INGREDIENT_TYPE_FILLING in types