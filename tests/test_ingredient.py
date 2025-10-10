import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class TestIngredient:
    @pytest.mark.parametrize("name", ["Ketchup", "Cheese", "Hot Sauce"])
    def test_get_name(self, name):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, name, 50)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize("price", [0, 25.5, 100])
    def test_get_price(self, price):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "Some", price)
        assert ingredient.get_price() == price

    @pytest.mark.parametrize("type_", [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING])
    def test_get_type(self, type_):
        ingredient = Ingredient(type_, "Test", 100)
        assert ingredient.get_type() == type_
