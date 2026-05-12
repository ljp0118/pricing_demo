from src.pricing import vip_price

def test_vip_discount():
    assert vip_price(100)==80