import pytest

from calculator.calculator import (
    squareNums,
    triNums,
    lazyCaterer,
    magicSquares,
    hypotenuse,
    triArea,
    power,
)

@pytest.mark.parametrize(
    "mock_x, expected_result",
    [ 
        pytest.param(5, 25, id="Square of 5"),
        pytest.param(-3, 9, id="Square of -3"),
        pytest.param(13, 169, id="Square of 13"),
    ],
)
def test_squareNums(mock_x, expected_result):
    """Tests the squareNums function"""
    actual_result = squareNums(mock_x)
    assert expected_result == actual_result


@pytest.mark.parametrize(
    "mock_x, expected_result",
    [ 
        pytest.param(5, 15, id="Tri of 5"),
        pytest.param(-3, 3, id="Tri of -3"),
        pytest.param(13, 91, id="Tri of 13"),
    ],
)
def test_triNums(mock_x, expected_result):
    """Tests the triNums function"""
    actual_result = triNums(mock_x)
    assert expected_result == actual_result


@pytest.mark.parametrize(
    "mock_x, expected_result",
    [ 
        pytest.param(5, 16, id="Lazy caterer of 5"),
        pytest.param(-3, 4, id="Lazy caterer of -3"),
        pytest.param(13, 92, id="Lazy caterer of 13"),
    ],
)
def test_lazyCaterer(mock_x, expected_result):
    """Tests the lazyCaterer function"""
    actual_result = lazyCaterer(mock_x)
    assert expected_result == actual_result


@pytest.mark.parametrize(
    "mock_x, expected_result",
    [ 
        pytest.param(5, 65, id="Magic square of 5"),
        pytest.param(-3, -15, id="Magic square of -3"),
        pytest.param(13, 1105, id="Magic square of 13"),
    ],
)    
def test_magicSquares(mock_x, expected_result):
    """Tests the magicSquares function"""
    actual_result = magicSquares(mock_x)
    assert expected_result == actual_result


@pytest.mark.parametrize(
    "mock_x,mock_y,expected_result",
    [ 
        pytest.param(5, 4, 6.4031242374328485, id="Hypotenuse of 5 and 4"),
        pytest.param(6, 3, 6.708203932499369, id="Hypotenuse of 6 and 3"),
        pytest.param(13, 13, 18.384776310850234, id="Hypotenuse of 13 and 13"),
    ],
)
def test_hypotenuse(mock_x, mock_y, expected_result):
    """Tests the hypotenuse function"""
    actual_result = hypotenuse(mock_x, mock_y)
    assert expected_result == actual_result


@pytest.mark.parametrize(
    "mock_x, mock_y, expected_result",
    [ 
        pytest.param(5, 10, 25, id="TriArea of 5 and 10"),
        pytest.param(20, 15, 150, id="TriArea of 20 and 15"),
        pytest.param(13, 6, 39, id="TriArea of 13 and 6"),
    ],
) 
def test_triArea(mock_x, mock_y, expected_result):
    """Tests the triArea function"""
    actual_result = triArea(mock_x, mock_y)
    assert expected_result == actual_result


@pytest.mark.parametrize(
    "mock_x, mock_y, expected_result",
    [ 
        pytest.param(5, 2, 25, id="Power of 5 and 2"),
        pytest.param(-3, 3, -27, id="Power of -3 and 3"),
        pytest.param(13, 4, 28561, id="Power of 13 and 4"),
    ],
)   
def test_power(mock_x, mock_y, expected_result):
    """Tests the power function"""
    actual_result = power(mock_x, mock_y)
    assert expected_result == actual_result     