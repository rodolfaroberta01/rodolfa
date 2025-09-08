class Autor:
	def __init__ (self, nome,nacionalidade):
		self.nome=nome
		self.nacionalidade = nacionalidade

class Livros:

	def __init__ (self, titulo, ano, autor):
		self.titulo = titulo
		self.ano = ano 	
		self.autor = autor #agregação

class Biblioteca:

	def __init__ (self, nome):
		self.nome = nome
		self.livro = [] #composição

		def criar_livro(self, titulo, ano, autor):
			livro = Livros(titulo, ano, autor)
			self.livro.append(livro)
			return livro
		
		def listar_livros(self):
			return self.livro
		print(f"\nLivros da Biblioteca {self.nome}:")
		for livro in self.livro:
			print(f"Título: {livro.titulo}, Ano: {livro.ano}, Autor: {livro.autor.nome}, Nacionalidade: {livro.autor.nacionalidade}")

class usuario:
	def __init__ (self, nome, biblioteca):
		self.nome = nome
		self.biblioteca = biblioteca #associação

	def pegar_livro(self, livro): #dependência
		if livro in self.biblioteca.livro:
			self.biblioteca.livro.remove(livro)
			print(f"{self.nome} pegou o livro '{livro.titulo}' da biblioteca '{self.biblioteca.nome}'.")
		else:
			print(f"O livro '{livro.titulo}' não está disponível na biblioteca '{self.biblioteca.nome}'.")


def main():
			autor1 = Autor("Machado de Assis", "Brasileiro")
			autor2 = Autor("George Orwell", "Inglês")

			biblioteca = Biblioteca("Biblioteca Central")

			livro1 = biblioteca.criar_livro("Dom Casmurro", 1899, autor1)
			livro2 = biblioteca.criar_livro("1984", 1949, autor2)

			biblioteca.listar_livros()

			usuario1 = usuario("Alice", biblioteca)
			usuario1.pegar_livro(livro1)
			usuario1.pegar_livro(livro2)


			if __name__ == "__main__":
				main()