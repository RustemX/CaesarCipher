import cypher

def test_spec_example():
    assert cypher.encrypt("э") == "Д"
    assert cypher.decrypt("Д") == "э"

def test_shift_comes_from_sid():
    assert cypher.encrypt("abc") == "hij"
    assert cypher.encrypt("0") == "7"
    assert cypher.encrypt(" ") == "6"      # пробел замыкает круг
    assert cypher.encrypt("Я") == "g"      # переход из кириллицы в латиницу

def test_sid_override():
    assert cypher.encrypt("abc", sid=11) == "abc"    # 11 % 11 == 0
    assert cypher.decrypt("abc", sid=22) == "abc"

def test_roundtrip():
    text = "Привет, мир! 123"
    assert cypher.encrypt(text) == "Цчпилщ=6упч(689а"
    assert cypher.decrypt("Цчпилщ=6упч(689а") == text

def test_empty():
    assert cypher.encrypt("") == ""

if __name__ == "__main__":
    test_spec_example()
    test_shift_comes_from_sid()
    test_sid_override()
    test_roundtrip()
    test_empty()
    print("все тесты зелёные")