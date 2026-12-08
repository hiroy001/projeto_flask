# disciplina_service.py: guarda e entrega os dados das disciplinas (em memória)

lista_disciplina = [
    {"id": 1, "nome": "Programação Web", "carga_horaria": 80, "semestre": 3},
    {"id": 2, "nome": "Banco de Dados", "carga_horaria": 60, "semestre": 2},
    {"id": 3, "nome": "Engenharia de Software", "carga_horaria": 60, "semestre": 4},
]

id_base = 3


def listar():
    return lista_disciplina


def cadastrar(nome, carga_horaria, semestre):
    global id_base

    id_base += 1
    novo_id = id_base

    disciplina = {
        "id": novo_id,
        "nome": nome,
        "carga_horaria": carga_horaria,
        "semestre": semestre,
    }
    lista_disciplina.append(disciplina)
    return disciplina


def buscar(id_disciplina):
    for disciplina in lista_disciplina:
        if disciplina["id"] == id_disciplina:
            return disciplina
    return None


def editar(id_disciplina, nome, carga_horaria, semestre):
    disciplina = buscar(id_disciplina)

    if disciplina is not None:
        disciplina["nome"] = nome
        disciplina["carga_horaria"] = carga_horaria
        disciplina["semestre"] = semestre
    return disciplina


def remover(id: int):
    target = None

    for disciplina in lista_disciplina:
        if disciplina["id"] == id:
            target = disciplina
            break

    if not target:
        return

    lista_disciplina.remove(target)
