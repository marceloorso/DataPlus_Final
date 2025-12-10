class Cliente:
    def __init__(self, nome, email, idade, cidade, nif):
        self.nome = nome; self.email = email; self.idade = idade
        self.cidade = cidade; self.nif = nif
    def __str__(self):
        return f"{self.nome} | {self.email} | {self.idade} | {self.cidade} | {self.nif}"
