import pytest

from checks import check_status, check_time, parse_body


def test_check_status_passes(ok_dict):
    check_status(ok_dict)


def test_check_time_fails(ok_dict):
    with pytest.raises(AssertionError, match="actual 350"):
        check_time(ok_dict, limit=300)


def test_check_time_no_field():
    resp = {"status_code": 200}
    with pytest.raises(AssertionError, match="нет поля time_ms"):
        check_time(resp)


def test_parse_body_bad_json():
    with pytest.raises(AssertionError, match="json body"):
        parse_body("aaaa")