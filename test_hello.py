from hello import hello

def test_default():
    assert hello() == "Hello, world"
    
def test_argument():
    for name in["hermoine", "harry", "ron"]:
            assert hello("kanchan") == "Hello, kanchan"