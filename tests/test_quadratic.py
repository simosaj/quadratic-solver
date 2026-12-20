from quadratic import solve

import pytest
def test_environment():
    assert True

def test_solve():
    assert solve(1,-3,2)== pytest.approx((1,2))

def test_seul():
    assert len(solve(1,-4,4)) == 1

def test_vide():
    assert len(solve(1,1,1)) == 0

def test_zero_division():
    assert solve(0,2,-6) == [3]

def test_c():
    assert solve(0,0,5) == []

def test_0():
    with pytest.raises(ValueError):
        solve(0,0,0)