import pytest

from gole_tools.config import Limits
from gole_tools.errors import GoleInputError
from gole_tools.gole_core import decimal_to_gole, gole_pairs, gole_to_decimal, validate_gole
from gole_tools.svg import render_svg


def test_decimal_to_gole():
    assert decimal_to_gole("123", Limits()) == "0123"
    assert decimal_to_gole("12.5", Limits()) == "12.50"
    assert decimal_to_gole("-4.5", Limits()) == "-04.50"


def test_gole_to_decimal_preserves_long_identifier():
    assert gole_to_decimal("000123456789", "ligature", Limits()) == "000123456789"


def test_gole_to_decimal_round_trip():
    assert gole_to_decimal("0123", "ligature", Limits()) == "123"
    assert gole_to_decimal("12.50", "ligature", Limits()) == "12.5"


def test_pua_round_trip():
    assert validate_gole("\ue441", "pua", Limits())
    assert gole_to_decimal("\ue441", "pua", Limits()) == "00"


def test_valid_sequence():
    assert validate_gole("0123", "ligature", Limits())
    assert validate_gole("-04.50", "ligature", Limits())


@pytest.mark.parametrize("value", ["", "12abc", "12.34.56", "++12", "１２"])
def test_invalid_sequences(value):
    assert not validate_gole(value, "ligature", Limits())


@pytest.mark.parametrize("value", ["", "12x", "9" * 10001])
def test_invalid_decimal(value):
    with pytest.raises(GoleInputError):
        decimal_to_gole(value, Limits())


def test_oversized_gole():
    with pytest.raises(GoleInputError):
        validate_gole("0" * 10001, "ligature", Limits())


def test_pairs():
    assert gole_pairs("0123", Limits()) == ["01", "23"]


def test_safe_svg_escapes_text():
    svg = render_svg("0123", 800, 200, Limits())
    assert "<script" not in svg
    assert 'viewBox="0 0 800 200"' in svg
