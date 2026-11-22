import pytest
from unittest.mock import Mock

class TestBurger:

    def test_set_buns(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient

    def test_remove_ingredient(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 0

    def test_move_ingredient(self, burger):
        ing1 = Mock()
        ing1.get_name.return_value = "Ing1"
        ing2 = Mock()
        ing2.get_name.return_value = "Ing2"
        
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        
        burger.move_ingredient(0, 1)
        
        assert burger.ingredients[0].get_name() == "Ing2"
        assert burger.ingredients[1].get_name() == "Ing1"

    @pytest.mark.parametrize("bun_price, ing_price, expected_price", [
        (100.0, 50.0, 250.0),
        (200.0, 0.0, 400.0),
        (0.0, 100.0, 100.0),
    ])
    def test_get_price(self, burger, bun_price, ing_price, expected_price):
        bun = Mock()
        bun.get_price.return_value = bun_price
        
        ingredient = Mock()
        ingredient.get_price.return_value = ing_price
        
        burger.set_buns(bun)
        burger.add_ingredient(ingredient)
        
        assert burger.get_price() == expected_price

    def test_get_receipt(self, burger, mock_bun, mock_ingredient):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        
        expected_receipt = (
            '(==== Тестовая булка ====)\n'
            '= filling Тестовый ингредиент =\n'
            '(==== Тестовая булка ====)\n'
            '\n'
            'Price: 5510.0'
        )
        
        assert burger.get_receipt() == expected_receipt