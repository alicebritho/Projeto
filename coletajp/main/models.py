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
    if not caminho.exists:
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
            usuarios_existentes = list(csv.DictReader(arquivo_leitura))
            novo_id = len(usuarios_existentes) + 1

    with open(caminho, 'a', newline='', encoding='utf-8') as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        if novo:
            escritor.writeheader()

        escritor.writerow({
            'id': novo_id,
            'nome': nome,
            'email': email,
            'senha': generate_password_hash(senha),
            'perfil': perfil,
        })

def carregar_usuarios()->list:
    PASTA_DADOS.mkdir(exist_ok=True)
    caminho = PASTA_DADOS / 'usuarios.csv'
    novo = not caminho.exists()
    usuarios_existentes = []
    if novo:
        return usuarios_existentes
    else:
        with open(caminho, 'r', newline='', encoding='utf-8') as arquivo_users:
            usuarios_existentes = list(csv.DictReader(arquivo_users))
        return usuarios_existentes  

#desconecta o usuário

def desconectar_usuario() -> bool:
    chaves_usuario= ['usuario_id', 'usuario_nome', 'usuario_email', 'usuario_perfil', 'usuario']
    was_logado = any(chave in session for chave in chaves_usuario)

    for chave in chaves_usuario:
        session.pop(chave, None)

    return was_logado #retorna True se o usuário foi desconectado ou False se nem estava conectado antes