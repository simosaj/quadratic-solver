from quadratic import solve
import pytest
def test_environment():
    assert True

def test_solve():
    assert solve(1,-3,2)== pytest.approx((1,2))