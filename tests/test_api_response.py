import pytest

from api_response import ApiResponse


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

@pytest.mark.slow
@pytest.mark.parametrize("time_ms", [1500, 2000, 5000])
def test_slow_response_fails_many(time_ms):
    resp = ApiResponse(200, time_ms)
    with pytest.raises(AssertionError):
        resp.check_time()   


@pytest.mark.parametrize("status", [400, 404, 500, 503])
def test_check_status_fails_many(status):
    resp = ApiResponse(status, 350)
    with pytest.raises(AssertionError, match="ожидали 200"):
        resp.check_status(200)


def test_bad_status_fails():
    resp = ApiResponse(500, 100) 
    with pytest.raises(AssertionError):
        resp.check_status(200)

@pytest.mark.slow
def test_slow_ms_response_fails():
    resp = ApiResponse(200, 2000)
    with pytest.raises(AssertionError):
        resp.check_time() 