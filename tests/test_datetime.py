from tools.datetime_tool import get_current_datetime


def test_valid_timezone():
    result = get_current_datetime("Asia/Kolkata")
    assert "Asia/Kolkata" in result
    assert "Current date and time:" in result


def test_invalid_timezone():
    result = get_current_datetime("Not/A_Real_Zone")
    assert result.startswith("Error:")
