# qa-automation-learning

My learning path from manual QA to QA Automation with Python and pytest.

## Tech stack

- Python 3.15
- pytest 9
- Git, GitHub

## How to run tests

```bash
source .venv/Scripts/activate
pip install pytest
pytest -v                   # run all tests
pytest -v -m slow           # run only slow tests
pytest -v -m "not slow"     # run all tests except slow
```
## Project structure

```
api_response.py           # ApiResponse class: status and time checks
checks.py                 # helper checks for dict responses
pytest.ini                # pytest settings: markers, --strict-markers
lesson_*.py               # practice scripts from lessons
tests/
    conftest.py           # shared fixtures
    test_api_response.py  # tests for ApiResponse (parametrize, markers)
    test_checks.py        # tests for checks.py
    test_config.py        # environment variables (monkeypatch)
    test_files.py         # temporary files (tmp_path)
    test_output.py        # console output (capsys)
    test_users.py         # yield fixture with cleanup
```