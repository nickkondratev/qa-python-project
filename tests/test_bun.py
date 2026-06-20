import pytest
from praktikum.bun import Bun

class TestBun:
    """Тесты класса Bun"""

    def test_get_name_return_correct_value(self):
        bun = Bun("black bun", 100)
        assert bun.get_name() == "black bun"

    def test_get_price_return_correct_value(self):
        bun = Bun("white bun", 200)
        assert bun.get_price() == 200

    @pytest.mark.parametrize(
        "name, price",
        [
            ("black bun", 100),
            ("white bun", 200),
            ("red bun", 300),
        ]
    )
    def test_bun_creation_with_different_data(self, name, price):
        bun = Bun(name, price)
        assert bun.get_name() == name
        assert bun.get_price() == price