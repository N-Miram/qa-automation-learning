import pytest

from api_response import ApiResponse


@pytest.fixture              
def ok_resp():               
    return ApiResponse(200, 350)


def test_status_code_is_saved(ok_resp): 
    assert ok_resp.status_code == 200


def test_time_is_saved(ok_resp):
    assert ok_resp.time_ms == 350


def test_slow_response_fails():
    slow = ApiResponse(500, 2000)
    with pytest.raises(AssertionError):
        slow.check_time()


def test_check_status_passes(ok_resp):
    ok_resp.check_status(200)  


def test_check_status_fails():
    resp = ApiResponse(500, 350)
    with pytest.raises(AssertionError, match="получили 500"):
        resp.check_status(200) 


def test_custom_limit_fails(ok_resp):
    with pytest.raises(AssertionError, match="лимит 300"):
        ok_resp.check_time(limit=300)