from praktikum.database import Database
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

def test_database_contents():
    db = Database()

    buns = db.available_buns()
    ingredients = db.available_ingredients()

    assert all(isinstance(bun, Bun) for bun in buns)
    assert all(isinstance(ing, Ingredient) for ing in ingredients)

    assert any(bun.get_name() == "black bun" for bun in buns)

    assert any(ing.get_type() == INGREDIENT_TYPE_SAUCE for ing in ingredients)
    assert any(ing.get_type() == INGREDIENT_TYPE_FILLING for ing in ingredients)
