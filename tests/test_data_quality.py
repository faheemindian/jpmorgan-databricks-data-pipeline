
def check_data_quality(duplicate_records, null_keys,
                       null_business_fields, negative_values):

    if (duplicate_records == 0
        and null_keys == 0
        and null_business_fields == 0
        and negative_values == 0):
        return "PASS"

    return "FAIL"


def test_valid_data():
    result = check_data_quality(0, 0, 0, 0)
    assert result == "PASS"


def test_duplicate_records():
    result = check_data_quality(1, 0, 0, 0)
    assert result == "FAIL"


def test_null_keys():
    result = check_data_quality(0, 1, 0, 0)
    assert result == "FAIL"


def test_missing_business_fields():
    result = check_data_quality(0, 0, 1, 0)
    assert result == "FAIL"


def test_negative_values():
    result = check_data_quality(0, 0, 0, 1)
    assert result == "FAIL"
