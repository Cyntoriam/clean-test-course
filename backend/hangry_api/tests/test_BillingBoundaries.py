import pytest
from api.controllers import Delivery, Tax, Total
from django_mock_queries.query import MockModel, MockSet


@pytest.mark.parametrize(
    ("quantity", "distance", "expected"),
    [
        (10, 6, 5),
        (11, 5, 5),
        (5, 4, 2.5),
    ],
)
def test_delivery_fee_at_thresholds(quantity, distance, expected):
    order = MockSet()
    order.add(MockModel(quantity=quantity))

    assert Delivery.calculate(order, distance) == expected


def test_tax_is_zero_for_an_empty_order():
    assert Tax.calculate(0, 0) == 0


def test_total_includes_subtotal_delivery_and_tax():
    order = MockSet()
    order.add(MockModel(quantity=2, item=MockModel(price=3.5)))

    assert Total.calculate(order, 2.5) == 10.28


def test_total_is_zero_for_an_empty_order():
    assert Total.calculate(MockSet(), 0) == 0
