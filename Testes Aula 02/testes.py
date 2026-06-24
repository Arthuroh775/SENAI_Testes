def eh_par (numero) :
    return numero % 2 == 0

#01. Número Par
def test_numero_par():
    assert eh_par(4) == True

#chamadas de teste 

test_numero_par()
