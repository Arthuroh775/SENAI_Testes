#Aluno: Classe Locadora/Cinema

class Cinema:
    def __init__(self):
        self.filmes = []
    
    def adicionar_filmes (self,titulo):
        if not titulo: 
            raise ValueError("Filme inválido")
        self.filmes.append(titulo)
    
    def reservar_sessoes (self,titulo):
        if titulo not in self.filmes: 
            raise ValueError("Filme não encontrado")
        self.filmes.remove(titulo)
    
    def quantidade_filmes (self):
        return len(self.filmes)