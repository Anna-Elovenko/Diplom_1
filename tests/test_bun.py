import pytest
from praktikum.bun import Bun

@pytest.mark.parametrize("name, price", [
    ("white", 10),
    ("pink", 0),
    ("special", 123.456),
])
def test_bun_getters(name, price):
    bun = Bun(name, price)
    assert bun.get_name() == name
    assert bun.get_price() == price
