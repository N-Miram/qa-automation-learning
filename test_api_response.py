import pytest

from api_response import ApiResponse


@pytest.fixture              
def ok_resp():               
    return ApiResponse(200, 350)


@pytest.fixture
def slow_resp():
    return ApiResponse(500, 2000)


def test_status_code_is_saved(ok_resp): 
    assert ok_resp.status_code == 200


def test_time_is_saved(ok_resp):
    assert ok_resp.time_ms == 350


def test_slow_response_fails(slow_resp):
    with pytest.raises(AssertionError, match="2000ms"):
        slow_resp.check_time()


def test_check_status_passes(ok_resp):
    ok_resp.check_status(200)  


def test_check_status_fails():
    resp = ApiResponse(500, 350)
    with pytest.raises(AssertionError, match="получили 500"):
        resp.check_status(200) 


def test_custom_limit_fails(ok_resp):
    with pytest.raises(AssertionError, match="лимит 300"):
        ok_resp.check_time(limit=300)


def test_slow_status_fails(slow_resp):
    with pytest.raises(AssertionError, match="получили 500"):
        slow_resp.check_status(200)


@pytest.mark.parametrize("time_ms", [100, 500, 999])   
def test_fast_response_passes(time_ms):                
    resp = ApiResponse(200, time_ms)                   
    resp.check_time()        


@pytest.mark.parametrize("time_ms", [1500, 2000, 5000])
def test_slow_response_fails_many(time_ms):
    resp = ApiResponse(200, time_ms)
    with pytest.raises(AssertionError):
        resp.check_time()                            