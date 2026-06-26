from datetime import datetime, timedelta

# CLASSES
class Livro:
    def __init__(self, codigo, titulo, autor, ano, tema, subtema):
        self.codigo = codigo
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.tema = tema
        self.subtema = subtema
        self.disponivel = True

class Utilizador:
    def __init__(self, nome, nif):
        self.nome = nome
        self.nif = nif

# LISTAS

livros = [
    Livro("L001", "1984", "George Orwell", 1949, "Ficção", "Distopia"),
    Livro("L002", "O Alquimista", "Paulo Coelho", 1988, "Ficção", "Aventura"),
    Livro("L003", "Dom Quixote", "Cervantes", 1605, "Clássico", "Romance"),
    Livro("L004", "A Arte da Guerra", "Sun Tzu", -500, "Estratégia", "Militar"),
    Livro("L005", "Harry Potter", "J.K. Rowling", 1997, "Fantasia", "Magia")
]

utilizadores = []
emprestimos = []

# ADICIONAR LIVRO
def adicionar():

    codigo = input("Código: ")

    for livro in livros:
        if livro.codigo == codigo:
            print("Livro já existe.")
            return

    titulo = input("Título: ")
    autor = input("Autor: ")

    try:
        ano = int(input("Ano: "))
    except:
        print("Ano inválido.")
        return

    tema = input("Tema: ")
    subtema = input("Subtema: ")

    novo = Livro(codigo, titulo, autor, ano, tema, subtema)
    livros.append(novo)

    print("Livro adicionado com sucesso.")

# REMOVER LIVRO
def remover():

    codigo = input("Código do livro: ")

    livro = None

    for l in livros:
        if l.codigo == codigo:
            livro = l

    if livro == None:
        print("Livro não encontrado.")
        return

    for emp in emprestimos:
        if emp[0] == codigo:
            print("Livro emprestado. Não pode remover.")
            return

    livros.remove(livro)

    print("Livro removido.")

# BUSCAR LIVRO
def buscar():

    termo = input("Pesquisar: ").lower()

    encontrou = False

    for livro in livros:

        if (termo in livro.codigo.lower()
                or termo in livro.titulo.lower()
                or termo in livro.autor.lower()):

            encontrou = True

            print("\n----------------")
            print("Código:", livro.codigo)
            print("Título:", livro.titulo)
            print("Autor:", livro.autor)
            print("Ano:", livro.ano)
            print("Tema:", livro.tema)
            print("Subtema:", livro.subtema)
            print("Disponível:", livro.disponivel)

    if encontrou == False:
        print("Nenhum livro encontrado.")

# EMPRESTAR
def emprestar():

    codigo = input("Código do livro: ")

    livro = None

    for l in livros:
        if l.codigo == codigo:
            livro = l

    if livro == None:
        print("Livro não encontrado.")
        return

    if livro.disponivel == False:
        print("Livro já emprestado.")
        return

    nome = input("Nome: ")
    nif = input("NIF: ")

    existe = False

    for u in utilizadores:
        if u.nif == nif:
            existe = True

    if existe == False:
        utilizadores.append(Utilizador(nome, nif))

    data_emp = datetime.now()
    data_dev = data_emp + timedelta(days=30)

    emprestimos.append([codigo, nome, nif, data_emp, data_dev])

    livro.disponivel = False

    print("Empréstimo realizado.")
    print("Devolver até:", data_dev.strftime("%d/%m/%Y"))

# DEVOLVER LIVRO
def devolver():

    codigo = input("Código do livro: ")

    for emp in emprestimos:

        if emp[0] == codigo:

            data_devolucao = emp[4]
            hoje = datetime.now()

            atraso = (hoje - data_devolucao).days

            if atraso > 0:
                multa = atraso * 2
                print("Atraso de", atraso, "dias.")
                print("Multa:", multa, "€")
            else:
                print("Livro devolvido dentro do prazo.")

            emprestimos.remove(emp)

            for livro in livros:
                if livro.codigo == codigo:
                    livro.disponivel = True

            print("Livro devolvido com sucesso.")
            return

    print("Empréstimo não encontrado.")

# LISTAR EMPRÉSTIMOS
def listar_emprestimos():

    if len(emprestimos) == 0:
        print("Não existem empréstimos.")
        return

    for emp in emprestimos:

        print("\n----------------")
        print("Código:", emp[0])
        print("Nome:", emp[1])
        print("NIF:", emp[2])
        print("Data do empréstimo:", emp[3].strftime("%d/%m/%Y"))
        print("Devolver até:", emp[4].strftime("%d/%m/%Y"))

# LISTAR UTILIZADORES
def listar_utilizadores():

    if len(utilizadores) == 0:
        print("Não existem utilizadores.")
        return

    for u in utilizadores:

        print("\n----------------")
        print("Nome:", u.nome)
        print("NIF:", u.nif)

        tem = False

        for emp in emprestimos:

            if emp[2] == u.nif:

                for livro in livros:

                    if livro.codigo == emp[0]:
                        print("Livro emprestado:", livro.titulo)
                        tem = True

        if tem == False:
            print("Nenhum livro emprestado.")

# MENU
def menu():

    while True:

        print(
            "\n===== BIBLIOTECA =====\n1 - Adicionar livro\n2 - Remover livro\n3 - Buscar livro\n4 - Emprestar livro\n5 "
            "- Devolver livro\n6 - Listar empréstimos\n7 - Listar utilizadores\n0 - Sair")

        op = input("Opção: ")

        if op == "1":
            adicionar()

        elif op == "2":
            remover()

        elif op == "3":
            buscar()

        elif op == "4":
            emprestar()

        elif op == "5":
            devolver()

        elif op == "6":
            listar_emprestimos()

        elif op == "7":
            listar_utilizadores()

        elif op == "0":
            print("A sair...")
            break

        else:
            print("Opção inválida.")

# INICIAR PROGRAMA

menu()