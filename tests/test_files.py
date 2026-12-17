import json


def test_write_and_read_user(tmp_path):        # просим у pytest временную папку
    file = tmp_path / "user.json"               # путь: «папка / имя файла»
    print("\n>>> файл тут:", file)              # покажем, где он лежит
    data = {"name": "Miram", "status": 200}     # Arrange: что запишем
    file.write_text(json.dumps(data))           # Act: dict → строка JSON → в файл
    loaded = json.loads(file.read_text())       # Act: файл → строка → dict
    assert loaded == data                       # Assert: прочитали то же, что записали