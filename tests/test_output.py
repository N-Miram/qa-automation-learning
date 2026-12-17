def greet(name):                          # функция, которая печатает
    print(f"Привет, {name}!")


def test_greet_prints(capsys):            # просим у pytest «ловушку» для print
    greet("Miram")                        # Act: функция печатает
    captured = capsys.readouterr()        # забираем всё, что напечатано
    assert captured.out == "Привет, Miram!\n"   # Assert: сравниваем текст