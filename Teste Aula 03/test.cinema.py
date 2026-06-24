from cinema import Cinema

def test_adicionar_filmes() :
    cine = Cinema()
    cine.adicionar_filmes("Backrooms - Arthur Radel")
    assert cine.quantidade_filmes() == 1

def test_reservar_sessoes():
    cine = Cinema()
    cine.adicionar_filmes("Vingadores - Neymar")
    cine.reservar_sessoes("Vingadores - Neymar")
    assert cine.quantidade_filmes() == 0 

test_adicionar_filmes()
test_reservar_sessoes()
