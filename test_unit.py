import pytest
from bank_app import deposit, withdraw, calculate_interest, check_loan_eligibility

def test_deposit_valid():
    assert deposit(100, 50) == 150

def test_deposit_invalid():
    with pytest.raises(ValueError):
        deposit(100, -10)

def test_withdraw_valid():
    assert withdraw(100, 50) == 50

def test_withdraw_invalid():
    with pytest.raises(ValueError):
        withdraw(100, 200)

def test_calculate_interest_valid():
    assert calculate_interest(1000, 5, 2) == 1102.5

def test_check_loan_eligibility_true():
    assert check_loan_eligibility(6000, 750) == True

def test_check_loan_eligibility_false():
    assert check_loan_eligibility(4000, 650) == False
