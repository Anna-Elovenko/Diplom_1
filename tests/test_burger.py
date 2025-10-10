from unittest.mock import Mock
from praktikum.burger import Burger

def create_mock_bun(price=100, name="Test Bun"):
    mock_bun = Mock()
    mock_bun.get_price.return_value = price
    mock_bun.get_name.return_value = name
    return mock_bun

def create_mock_ingredient(price=50, name="Ingredient", type_="FILLING"):
    mock_ing = Mock()
    mock_ing.get_price.return_value = price
    mock_ing.get_name.return_value = name
    mock_ing.get_type.return_value = type_
    return mock_ing

    
class TestBurger:
    def test_set_buns(self):
        burger = Burger()
        mock_bun = create_mock_bun()
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_get_price_only_bun(self):
        burger = Burger()
        mock_bun = create_mock_bun(price=120)
        burger.set_buns(mock_bun)
        assert burger.get_price() == 240
    
    def test_add_ingredient_and_get_price(self):
        burger = Burger()
        burger.set_buns(create_mock_bun(price=100))
        ing1 = create_mock_ingredient(price=40)
        ing2 = create_mock_ingredient(price=20)
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        expected_price = 100 * 2 + 40 + 20
        assert burger.get_price() == expected_price

    def test_remove_ingredient(self):
        burger = Burger()
        burger.set_buns(create_mock_bun())
        ing1 = create_mock_ingredient(name="ing1")
        ing2 = create_mock_ingredient(name="ing2")
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        burger.remove_ingredient(0)  
        assert burger.ingredients == [ing2]

    def test_move_ingredient(self):
        burger = Burger()
        burger.set_buns(create_mock_bun())
        ing1 = create_mock_ingredient(name="ing1")
        ing2 = create_mock_ingredient(name="ing2")
        ing3 = create_mock_ingredient(name="ing3")
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        burger.add_ingredient(ing3)
        burger.move_ingredient(0, 2)
        assert burger.ingredients == [ing2, ing3, ing1]

    def test_get_receipt(self):
        burger = Burger()
        mock_bun = create_mock_bun(name="Black Bun")
        burger.set_buns(mock_bun)
        ing1 = create_mock_ingredient(name="Cheese", type_="FILLING")
        ing2 = create_mock_ingredient(name="Ketchup", type_="SAUCE")
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)

        receipt = burger.get_receipt()

        expected_lines = [
            "(==== Black Bun ====)",
            "= filling Cheese =",
            "= sauce Ketchup =",
            "(==== Black Bun ====)\n",
            f"Price: {burger.get_price()}"
        ]

        for line in expected_lines:
            assert line in receipt
