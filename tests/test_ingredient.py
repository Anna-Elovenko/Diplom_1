import pytest
from praktikum.ingredient import Ingredient

@pytest.mark.parametrize("itype, name, price", [
    ("SAUCE", "hot sauce", 5.5),
    ("FILLING", "cutlet", 10),
    ("UNDEFINED", "test", 0),
])
def test_ingredient_getters(itype, name, price):
    ing = Ingredient(itype, name, price)
    assert ing.get_type() == itype
    assert ing.get_name() == name
    assert ing.get_price() == price
