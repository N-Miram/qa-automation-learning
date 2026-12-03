import pytest

from checks import check_status, check_time


def test_check_status_passes(ok_dict):
    check_status(ok_dict)


def test_check_time_fails(ok_dict):
    with pytest.raises(AssertionError, match="actual 350"):
        check_time(ok_dict, limit=300)