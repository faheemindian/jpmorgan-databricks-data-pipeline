def has_changed(old_record, new_record):
    return old_record != new_record


def test_unchanged_customer():
    assert has_changed(50000, 50000) == False


def test_balance_changed():
    assert has_changed(50000, 52000) == True


def test_new_customer():
    assert has_changed(None, 70000) == True