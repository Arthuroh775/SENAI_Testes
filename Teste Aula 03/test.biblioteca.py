from biblioteca import Biblioteca

def test_adicionar_livro(): #adicionar o mesmo nome da outra função
    bn = Biblioteca()
    bn.adicionar_livro("O Alquimista - Paulo Coelho")
    assert bn. quantidade_livros() == 1

def test_emprestar_livro ():
    bn = Biblioteca()
    bn.adicionar_livro("O Hobbit - JRR")
    bn.emprestar_livro("O Hobbit - JRR")
    assert bn.quantidade_livros() == 0 

test_adicionar_livro()
test_emprestar_livro()