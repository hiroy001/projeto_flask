# professor_service.py: guarda e entrega os dados dos professores (em memória)

lista_professor = [
    {
        "id": 1,
        "nome": "Marcos Oliveira",
        "email": "marcos@exemplo.com",
        "titulacao": "Mestre",
    },
    {
        "id": 2,
        "nome": "Paula Ribeiro",
        "email": "paula@exemplo.com",
        "titulacao": "Doutora",
    },
    {
        "id": 3,
        "nome": "Renato Alves",
        "email": "renato@exemplo.com",
        "titulacao": "Especialista",
    },
]

id_base = 3


def listar():
    return lista_professor


def cadastrar(nome, email, titulacao):
    global id_base

    id_base += 1
    novo_id = id_base

    professor = {"id": novo_id, "nome": nome, "email": email, "titulacao": titulacao}
    lista_professor.append(professor)
    return professor


def buscar(id_professor):
    for professor in lista_professor:
        if professor["id"] == id_professor:
            return professor
    return None


def editar(id_professor, nome, email, titulacao):
    professor = buscar(id_professor)

    if professor is not None:
        professor["nome"] = nome
        professor["email"] = email
        professor["titulacao"] = titulacao
    return professor


def remover(id: int):
    target = None

    for professor in lista_professor:
        if professor["id"] == id:
            target = professor
            break

    if not target:
        return

    lista_professor.remove(target)
