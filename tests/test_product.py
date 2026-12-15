import pytest
from product import Product
from errors import OutOfStockError, InvalidDataError

def test_decrease_quantity():
    product = Product(3, "Cola", 450, 8)
    product.decrease_quantity()
    assert product.quantity == 7

def test_decrease_quantity_when_empty():
    product=Product(8,"Fanta",650,0)
    with pytest.raises(OutOfStockError):
        product.decrease_quantity()

def test_negative_price():
    with pytest.raises(InvalidDataError):
        product = Product(9, "Cola", -900, 8)

def test_zero_price():
    with pytest.raises(InvalidDataError):
        product = Product(9, "Cola", 0, 8)

def test_negative_quantity():
    with pytest.raises(InvalidDataError):
        product = Product(7,"Sok",350,-5)

