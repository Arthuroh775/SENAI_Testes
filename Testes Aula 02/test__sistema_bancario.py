import pytest
from sistema_bancario import sacar

def test_saque_valido(): 
    assert sacar (100,20) == 80
def test_saque_maior_que_saldo():
    with pytest.raises(ValueError):
        sacar(100,150)