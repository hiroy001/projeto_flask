# curso_service.py: guarda e entrega os dados dos cursos (em memória)

lista_curso = [
    {"id": 1, "nome": "Técnico em Informática", "area": "Tecnologia da Informação"},
    {"id": 2, "nome": "Técnico em Edificações", "area": "Construção Civil"},
    {
        "id": 3,
        "nome": "Técnico em Eletrotécnica",
        "area": "Controle e Processos Industriais",
    },
]

id_base = 3


def listar():
    return lista_curso


def cadastrar(nome, area):
    global id_base

    id_base += 1
    novo_id = id_base

    curso = {"id": novo_id, "nome": nome, "area": area}
    lista_curso.append(curso)
    return curso


def buscar(id_curso):
    for curso in lista_curso:
        if curso["id"] == id_curso:
            return curso
    return None


def editar(id_curso, nome, area):
    curso = buscar(id_curso)

    if curso is not None:
        curso["nome"] = nome
        curso["area"] = area
    return curso


def remover(id: int):
    target = None

    for curso in lista_curso:
        if curso["id"] == id:
            target = curso
            break

    if not target:
        return

    lista_curso.remove(target)
