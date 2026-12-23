import pytest

from source import BankAccount


def test_default_initial_balance_and_empty_history():
    account = BankAccount()
    assert account.get_balance() == 0
    assert account.get_history() == []


def test_initial_balance_is_stored_and_not_recorded_in_history():
    account = BankAccount(100)
    assert account.get_balance() == 100
    assert account.get_history() == []


def test_negative_initial_balance_raises_value_error():
    with pytest.raises(ValueError):
        BankAccount(-1)


def test_deposit_increases_balance_and_records_operation():
    account = BankAccount(10)
    account.deposit(5)
    assert account.get_balance() == 15
    assert account.get_history() == [("deposit", 5)]


@pytest.mark.parametrize("amount", [0, -1])
def test_deposit_nonpositive_amount_raises_and_preserves_state(amount):
    account = BankAccount(10)
    account.deposit(2)

    with pytest.raises(ValueError):
        account.deposit(amount)

    assert account.get_balance() == 12
    assert account.get_history() == [("deposit", 2)]


def test_withdraw_decreases_balance_and_records_operation():
    account = BankAccount(100)
    account.withdraw(40)
    assert account.get_balance() == 60
    assert account.get_history() == [("withdraw", 40)]


def test_withdraw_entire_balance_is_allowed():
    account = BankAccount(50)
    account.withdraw(50)
    assert account.get_balance() == 0
    assert account.get_history() == [("withdraw", 50)]


@pytest.mark.parametrize("amount", [0, -1])
def test_withdraw_nonpositive_amount_raises_and_preserves_state(amount):
    account = BankAccount(10)
    account.deposit(2)

    with pytest.raises(ValueError):
        account.withdraw(amount)

    assert account.get_balance() == 12
    assert account.get_history() == [("deposit", 2)]


def test_withdraw_greater_than_balance_raises_and_preserves_state():
    account = BankAccount(50)
    account.deposit(10)

    with pytest.raises(ValueError):
        account.withdraw(61)

    assert account.get_balance() == 60
    assert account.get_history() == [("deposit", 10)]


def test_transfer_moves_funds_and_records_correct_operation_types():
    source = BankAccount(100)
    target = BankAccount(20)

    source.transfer(target, 30)

    assert source.get_balance() == 70
    assert target.get_balance() == 50
    assert source.get_history() == [("transfer_out", 30)]
    assert target.get_history() == [("transfer_in", 30)]


def test_transfer_entire_balance_is_allowed():
    source = BankAccount(50)
    target = BankAccount(10)

    source.transfer(target, 50)

    assert source.get_balance() == 0
    assert target.get_balance() == 60
    assert source.get_history() == [("transfer_out", 50)]
    assert target.get_history() == [("transfer_in", 50)]


def test_transfer_to_self_raises_and_preserves_state():
    account = BankAccount(100)

    with pytest.raises(ValueError):
        account.transfer(account, 10)

    assert account.get_balance() == 100
    assert account.get_history() == []


@pytest.mark.parametrize("amount", [0, -1])
def test_transfer_nonpositive_amount_raises_and_preserves_state(amount):
    source = BankAccount(100)
    target = BankAccount(50)

    with pytest.raises(ValueError):
        source.transfer(target, amount)

    assert source.get_balance() == 100
    assert target.get_balance() == 50
    assert source.get_history() == []
    assert target.get_history() == []


def test_transfer_exceeding_balance_raises_and_preserves_both_states():
    source = BankAccount(100)
    target = BankAccount(50)
    source.deposit(10)
    target.deposit(5)

    with pytest.raises(ValueError):
        source.transfer(target, 111)

    assert source.get_balance() == 110
    assert target.get_balance() == 55
    assert source.get_history() == [("deposit", 10)]
    assert target.get_history() == [("deposit", 5)]


def test_get_history_returns_copy():
    account = BankAccount(10)
    account.deposit(5)

    history = account.get_history()
    history.append(("deposit", 999))

    assert account.get_history() == [("deposit", 5)]


def test_history_records_operations_in_chronological_order():
    account = BankAccount(100)
    account.deposit(20)
    account.withdraw(30)
    account.deposit(10)

    assert account.get_balance() == 100
    assert account.get_history() == [
        ("deposit", 20),
        ("withdraw", 30),
        ("deposit", 10),
    ]