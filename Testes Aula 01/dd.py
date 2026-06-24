
# Retorna True se o número for par
def eh_par(numero):
    return numero % 2 == 0

# 01. Número Par
def test_numero_par():
    assert eh_par(4) == True

# 02. Número Impar
def test_numero_impar():
    assert eh_par(3) == True

# Chamadas de testes
test_numero_par()
test_numero_impar()