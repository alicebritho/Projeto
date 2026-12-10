#estrutura de banco de dados

from flask import session
import csv
from pathlib import Path
from werkzeug.security import generate_password_hash

PASTA_DADOS = Path('dados')

#cria o ponto

def salvar_ponto(ativo, nome, endereco, residuo, detalhe, cep, contato, usuario_id):
    PASTA_DADOS.mkdir(exist_ok=True)
    caminho = PASTA_DADOS / 'pontos.csv'
    novo = not caminho.exists()
    campos = ['ativo', 'id', 'nome', 'endereco', 'residuo', 'detalhe', 'cep', 'contato', 'usuario_id']

    if novo:
        novo_id=1
    else:
        with open(caminho, 'r', newline='', encoding='utf-8') as arquivo_leitura:
            pontos_existentes=list(csv.DictReader(arquivo_leitura))
            novo_id=len(pontos_existentes)+1

    with open(caminho, 'a', newline='', encoding='utf-8') as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        if novo: 
            escritor.writeheader() 

        escritor.writerow({
            'ativo': True,
            'id': novo_id,
            'nome': nome,
            'endereco': endereco,
            'residuo': residuo,
            'detalhe': detalhe,
            'cep': cep,
            'contato': contato,
            'usuario_id': usuario_id
        })

#leitura dos pontos

def ler_pontos():
    caminho = PASTA_DADOS / 'pontos.csv'
    if not caminho.exists():
        return[]
    with open(caminho, 'r', newline='', encoding='utf-8') as arquivo:
        pontos = list(csv.DictReader(arquivo))
    for ponto in pontos:
      ponto['ativo'] = ponto.get('ativo', 'True') == 'True'
    return pontos

#atualizar dados do ponto

def atualizar_ponto(ativo, id, nome, endereco, residuo, detalhe, cep, contato):
    caminho = PASTA_DADOS / 'pontos.csv'
    campos = ['ativo', 'id', 'nome', 'endereco', 'residuo', 'detalhe', 'cep', 'contato', 'usuario_id']
    pontos = ler_pontos()

    for ponto in pontos:
        if ponto['id'] == str(id):
            ponto['ativo'] = ativo
            ponto['nome'] = nome
            ponto['endereco'] = endereco
            ponto['residuo'] = residuo
            ponto['detalhe'] = detalhe
            ponto['cep'] = cep
            ponto['contato'] = contato

    with open(caminho, 'w', newline='', encoding='utf-8') as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(pontos)


#cria o usuário

def salvar_usuario(nome, email, senha, perfil):
    PASTA_DADOS.mkdir(exist_ok=True)
    caminho = PASTA_DADOS / 'usuarios.csv'
    novo = not caminho.exists()
    campos = ['id', 'nome', 'email', 'senha', 'perfil']

    if novo:
        novo_id = 1
    else:
        with open(caminho, 'r', newline='', encoding='utf-8') as arquivo_leitura:
            usuarios_existentes = carregar_usuarios()
            novo_id = len(usuarios_existentes) + 1

    with open(caminho, 'a', newline='', encoding='utf-8') as arquivo:
        if novo:
            linha = f"{campos[0]},{campos[1]},{campos[2]},{campos[3]},{campos[4]}\n"
            arquivo.write(linha)
        usuario={
            'id': novo_id,
            'nome': nome,
            'email': email,
            'senha': generate_password_hash(senha),
            'perfil': perfil,
        }
        linha = f"{usuario['id']},{usuario['nome']},{usuario['email']},{usuario['senha']},{usuario['perfil']}\n"
        arquivo.write(linha)

def carregar_usuarios()->list:
    PASTA_DADOS.mkdir(exist_ok=True)
    caminho = PASTA_DADOS / 'usuarios.csv'
    novo = not caminho.exists()
    usuarios_existentes = []
    if novo:
        return usuarios_existentes
    else:
        with open(caminho, 'r', newline='', encoding='utf-8') as arquivo_users:
            linhas = arquivo_users.readlines()
            for usuario in linhas[1:]:
                id, nome, email, senha, perfil = usuario.strip().split(',')
                usuarios_existentes.append({
                    'id': int(id),
                    'nome': nome,
                    'email': email,
                    'senha': senha,
                    'perfl': perfil
                })
        return usuarios_existentes  

#desconecta o usuário

def desconectar_usuario() -> bool:
    desconectou = session.pop('usuario_id', None) is not None
    session.pop('usuario_nome', None)
    return desconectou #retorna True se o usuário foi desconectado ou False se nem estava conectado antes
