import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestBurger:
    """Тесты класса Burger с моками"""

    def test_set_buns(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = "black bun"
        mock_bun.get_price.return_value = 100

        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient(self):
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient

    def test_remove_ingredient(self):
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 0

    def test_move_ingredient(self):
        burger = Burger()
        mock_1 = Mock()
        mock_2 = Mock()
        burger.add_ingredient(mock_1)
        burger.add_ingredient(mock_2)
        burger.move_ingredient(0, 1)
        assert burger.ingredients[0] == mock_2
        assert burger.ingredients[1] == mock_1

    def test_get_price_with_bun_and_ingredients(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100
        mock_ingredient_1 = Mock()
        mock_ingredient_1.get_price.return_value = 50
        mock_ingredient_2 = Mock()
        mock_ingredient_2.get_price.return_value = 30

        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_1)
        burger.add_ingredient(mock_ingredient_2)

        assert burger.get_price() == 280  # 100*2 + 50 + 30

    def test_get_price_with_only_bun(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = 200
        burger.set_buns(mock_bun)
        assert burger.get_price() == 400  # 200*2

    def test_get_receipt(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = "black bun"
        mock_bun.get_price.return_value = 100

        mock_ingredient = Mock()
        mock_ingredient.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_ingredient.get_name.return_value = "hot sauce"
        mock_ingredient.get_price.return_value = 100

        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)

        receipt = burger.get_receipt()
        assert "(==== black bun ====)" in receipt
        assert "= sauce hot sauce =" in receipt
        assert "Price: 300" in receipt  # 100*2 + 100

    @pytest.mark.parametrize(
        "bun_price, ingredient_prices, expected_total",
        [
            (100, [50], 250),
            (200, [100, 50], 550),
            (100, [], 200),
            (300, [100, 200, 300], 1200),
        ]
    )
    def test_get_price_with_different_prices(self, bun_price, ingredient_prices, expected_total):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = bun_price
        burger.set_buns(mock_bun)

        for price in ingredient_prices:
            mock_ingredient = Mock()
            mock_ingredient.get_price.return_value = price
            burger.add_ingredient(mock_ingredient)

        assert burger.get_price() == expected_total