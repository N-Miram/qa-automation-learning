import pytest

from api_response import ApiResponse


def test_status_code_is_saved():
    resp = ApiResponse(200, 350)    
    assert resp.status_code == 200


def test_time_is_saved():
    resp = ApiResponse(200, 350)
    assert resp.time_ms == 350


def test_slow_response_fails():
    slow = ApiResponse(500, 2000)
    with pytest.raises(AssertionError):
        slow.check_time()

def test_check_status_passes():
    resp = ApiResponse(200, 350)
    resp.check_status(200)  


def test_check_status_fails():
    resp = ApiResponse(500, 350)
    with pytest.raises(AssertionError):
        resp.check_status(200) 


def test_custom_limit_fails():
    resp = ApiResponse(200, 350)
    with pytest.raises(AssertionError):
        resp.check_time(limit=300)