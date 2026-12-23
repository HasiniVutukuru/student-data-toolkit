import pytest

from data_tools.operations import count_words, find_maximum, filter_even


def test_count_words():
    assert count_words("Python is easy") == 3


def test_count_words_empty():
    assert count_words("") == 0


def test_count_words_extra_spaces():
    assert count_words("  Hello    World  ") == 2


def test_find_maximum():
    assert find_maximum([10, 25, 5, 40]) == 40


def test_find_maximum_negative():
    assert find_maximum([-10, -5, -20]) == -5


def test_find_maximum_empty():
    with pytest.raises(ValueError):
        find_maximum([])


def test_filter_even():
    assert filter_even([1, 2, 3, 4, 5, 6]) == [2, 4, 6]


def test_filter_even_empty():
    assert filter_even([]) == []


def test_filter_even_no_even():
    assert filter_even([1, 3, 5]) == []

def test_count_words_non_string():
    with pytest.raises(TypeError):
        count_words(123)


def test_find_maximum_decimal():
    assert find_maximum([2.5, 8.5, 4.5]) == 8.5


def test_filter_even_invalid_input():
    with pytest.raises(TypeError):
        filter_even([2, "hello", 4])