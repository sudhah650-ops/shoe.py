from store import store_bill

def test_store_bill():
    result = store_bill(1500.0, 2000.0, 15000.0, 3000.0, 2500.0)

    expected_output = (
        "Shoes: 1500.0\n"
        "Clothes: 2000.0\n"
        "Smartphone: 15000.0\n"
        "Smart Watch: 3000.0\n"
        "Bluetooth Speaker: 2500.0\n"
        "Total Purchase Amount: 24000.0"
    )

    assert result == expected_output
