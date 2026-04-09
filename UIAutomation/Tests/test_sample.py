import pytest


class TestSample:

    @pytest.mark.sanity
    @pytest.mark.parametrize('a,b,c', [(1, 2, 3), (10, 20, 30), (30, 30, 60)])
    def test_1(self, a, b, c):
        assert a+b == c, 'addition of two numbers are false'

    @pytest.mark.sanity
    @pytest.mark.parametrize('a,b,c', [(1, 2, -1), (10, 20, -10), (30, 30, 0)])
    def test_2(self, a, b, c):
        assert a-b == c, "sub of two numbers"