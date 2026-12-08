# aluno_service.py: guarda e entrega os dados dos alunos (em memória)

lista_aluno = [
    {"id": 1, "nome": "Ana Souza", "telefone": "(86) 99999-0001", "cidade": "Teresina"},
    {"id": 2, "nome": "Bruno Lima", "telefone": "(86) 99999-0002", "cidade": "Timon"},
    {
        "id": 3,
        "nome": "Carla Mendes",
        "telefone": "(86) 99999-0003",
        "cidade": "Parnaíba",
    },
]

id_base = 3


def listar():
    return lista_aluno


def cadastrar(nome, telefone, cidade):
    global id_base

    id_base += 1
    novo_id = id_base

    aluno = {"id": novo_id, "nome": nome, "telefone": telefone, "cidade": cidade}
    lista_aluno.append(aluno)
    return aluno


def buscar(id_aluno):
    for aluno in lista_aluno:
        if aluno["id"] == id_aluno:
            return aluno
    return None


def editar(id_aluno, nome, telefone, cidade):
    aluno = buscar(id_aluno)

    if aluno is not None:
        aluno["nome"] = nome
        aluno["telefone"] = telefone
        aluno["cidade"] = cidade
    return aluno


def remover(id: int):
    target = None

    for aluno in lista_aluno:
        if aluno["id"] == id:
            target = aluno
            break

    if not target:
        return

    lista_aluno.remove(target)
