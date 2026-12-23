import pytest
from source import BankAccount


def test_default_initial_balance_is_zero():
    account = BankAccount()
    assert account.get_balance() == 0
    assert account.get_history() == []


def test_initial_balance_is_used_and_not_recorded_in_history():
    account = BankAccount(125)
    assert account.get_balance() == 125
    assert account.get_history() == []


def test_negative_initial_balance_raises_value_error():
    with pytest.raises(ValueError):
        BankAccount(-1)


def test_deposit_increases_balance_and_records_operation():
    account = BankAccount(20)
    account.deposit(30)
    assert account.get_balance() == 50
    assert account.get_history() == [("deposit", 30)]


@pytest.mark.parametrize("amount", [0, -1, -50])
def test_deposit_non_positive_amount_raises_and_preserves_state(amount):
    account = BankAccount(100)
    account.deposit(10)
    balance_before = account.get_balance()
    history_before = account.get_history()

    with pytest.raises(ValueError):
        account.deposit(amount)

    assert account.get_balance() == balance_before
    assert account.get_history() == history_before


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


@pytest.mark.parametrize("amount", [0, -1, -20])
def test_withdraw_non_positive_amount_raises_and_preserves_state(amount):
    account = BankAccount(100)
    account.deposit(10)
    balance_before = account.get_balance()
    history_before = account.get_history()

    with pytest.raises(ValueError):
        account.withdraw(amount)

    assert account.get_balance() == balance_before
    assert account.get_history() == history_before


def test_withdraw_more_than_balance_raises_and_preserves_state():
    account = BankAccount(100)
    account.deposit(10)
    balance_before = account.get_balance()
    history_before = account.get_history()

    with pytest.raises(ValueError):
        account.withdraw(111)

    assert account.get_balance() == balance_before
    assert account.get_history() == history_before


def test_transfer_moves_money_and_records_both_sides():
    source = BankAccount(100)
    target = BankAccount(25)
    target.deposit(5)

    source.transfer(target, 30)

    assert source.get_balance() == 70
    assert source.get_history() == [("transfer_out", 30)]

    assert target.get_balance() == 60
    assert target.get_history() == [
        ("deposit", 5),
        ("transfer_in", 30),
    ]


def test_transfer_entire_balance_is_allowed():
    source = BankAccount(50)
    target = BankAccount(10)

    source.transfer(target, 50)

    assert source.get_balance() == 0
    assert source.get_history() == [("transfer_out", 50)]

    assert target.get_balance() == 60
    assert target.get_history() == [("transfer_in", 50)]


@pytest.mark.parametrize("amount", [0, -10])
def test_transfer_non_positive_amount_raises_and_preserves_both_accounts(amount):
    source = BankAccount(100)
    target = BankAccount(50)
    source.deposit(20)
    target.deposit(5)

    source_balance_before = source.get_balance()
    source_history_before = source.get_history()
    target_balance_before = target.get_balance()
    target_history_before = target.get_history()

    with pytest.raises(ValueError):
        source.transfer(target, amount)

    assert source.get_balance() == source_balance_before
    assert source.get_history() == source_history_before
    assert target.get_balance() == target_balance_before
    assert target.get_history() == target_history_before


def test_transfer_more_than_balance_raises_and_preserves_both_accounts():
    source = BankAccount(100)
    target = BankAccount(50)

    source_balance_before = source.get_balance()
    source_history_before = source.get_history()
    target_balance_before = target.get_balance()
    target_history_before = target.get_history()

    with pytest.raises(ValueError):
        source.transfer(target, 101)

    assert source.get_balance() == source_balance_before
    assert source.get_history() == source_history_before
    assert target.get_balance() == target_balance_before
    assert target.get_history() == target_history_before


def test_transfer_to_same_account_raises_and_preserves_state():
    account = BankAccount(100)
    account.deposit(20)
    balance_before = account.get_balance()
    history_before = account.get_history()

    with pytest.raises(ValueError):
        account.transfer(account, 10)

    assert account.get_balance() == balance_before
    assert account.get_history() == history_before


def test_history_is_in_chronological_order_across_operations():
    account = BankAccount(100)
    other = BankAccount()

    account.deposit(50)
    account.withdraw(20)
    account.transfer(other, 30)
    other.transfer(account, 5)

    assert account.get_balance() == 105
    assert account.get_history() == [
        ("deposit", 50),
        ("withdraw", 20),
        ("transfer_out", 30),
        ("transfer_in", 5),
    ]

    assert other.get_balance() == 25
    assert other.get_history() == [
        ("transfer_in", 30),
        ("transfer_out", 5),
    ]


def test_get_history_returns_copy():
    account = BankAccount()
    account.deposit(10)

    history = account.get_history()
    history.append(("withdraw", 5))
    history[0] = ("deposit", 999)

    assert account.get_history() == [("deposit", 10)]