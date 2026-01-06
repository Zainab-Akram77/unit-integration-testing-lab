import pytest
from bank_app import deposit, withdraw, calculate_interest, transfer

def test_transfer_valid():
    from_balance, to_balance = transfer(1000, 500, 300)
    assert from_balance == 700
    assert to_balance == 800

def test_transfer_insufficient():
    with pytest.raises(ValueError):
        transfer(100, 500, 200)

def test_transfer_then_interest():
    from_balance, to_balance = transfer(1000, 500, 500)
    new_balance = calculate_interest(to_balance, 10, 1)
    assert new_balance == 1100
