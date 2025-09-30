import pytest
from geometry.circle import Circle
import math

def test_circle_area():
    c = Circle(1)
    assert math.isclose(c.area(), math.pi)

def test_invalid_radius():
    with pytest.raises(ValueError):
        Circle(-1)
