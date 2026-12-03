import pytest

from api_response import ApiResponse


@pytest.fixture              
def ok_resp():               
    return ApiResponse(200, 350)


@pytest.fixture
def slow_resp():
    return ApiResponse(500, 2000)