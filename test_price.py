import price_info as price

def test_total_cost():
    expected_result = 46.75
    result = price.total_cost_shopping()
    assert result == expected_result

def test_fruit_cost():
    expected_result = 12.0
    result = price.cost_of_fruits("apple",10)
    assert result == expected_result