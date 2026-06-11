import pytest
from B1 import deposit_logic, transfer_logic

INITIAL_BALANCE = 5000000

def test_deposit_success():
    new_balance = deposit_logic(INITIAL_BALANCE, 2000000)
    assert new_balance == 7000000


def test_transfer_insufficient_balance():
    result = transfer_logic(INITIAL_BALANCE, "0912345678", 6000000)
    assert result == "Giao dịch thất bại: Số dư của bạn không đủ."


def test_invalid_amount():
    result = deposit_logic(INITIAL_BALANCE, -500000)
    assert result == "Lỗi: Số tiền giao dịch phải lớn hơn 0."