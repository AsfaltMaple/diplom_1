import pytest
from unittest.mock import Mock
from praktikum.burger import Burger

### ======================
### ФИКСТУРЫ
### ======================

@pytest.fixture
def burger():
    #Создает чистый бургер перед каждым тестом
    return Burger()

@pytest.fixture
def mock_bun():
    #Создает мок булочки с заданными параметрами
    bun = Mock()
    bun.get_name.return_value = "Тестовая булка"
    bun.get_price.return_value = 1255.0
    return bun

@pytest.fixture
def mock_ingredient():
    #Создает мок ингредиента с заданными параметрами
    ingredient = Mock()
    ingredient.get_name.return_value = "Тестовый ингредиент"
    ingredient.get_price.return_value = 3000.0
    ingredient.get_type.return_value = "FILLING" # Тип: начинка
    return ingredient