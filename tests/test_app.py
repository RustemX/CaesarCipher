import app

def test_find_invalid_line():
    assert app.find_invalid_line([]) is None
    assert app.find_invalid_line([""]) is None
    assert app.find_invalid_line(["abc", "Привет, мир!"]) is None
    assert app.find_invalid_line(["ok", "ok", "ok", "ok", "№5"]) == 5
    assert app.find_invalid_line(["a\tb"]) == 1
    
if __name__ == "__main__":
    test_find_invalid_line()
    print("все тесты выполнены успешно")