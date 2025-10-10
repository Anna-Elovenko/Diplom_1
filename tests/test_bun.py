import pytest
from praktikum.bun import Bun

class TestBun:
    @pytest.mark.parametrize("name", ["White", "Pink", "Special"])
    def test_get_name(self, name):
        bun = Bun(name, 100)
        assert bun.get_name() == name

    @pytest.mark.parametrize("price", [0, 10.5, 123.45])
    def test_get_price(self, price):
        bun = Bun("Test Bun", price)
        assert bun.get_price() == price
