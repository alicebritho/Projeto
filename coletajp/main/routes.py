#rotas do site

from flask import render_template, url_for, request, redirect, flash, session
from . import app, models
import os

#homepage

@app.route("/")
def homepage():
    return render_template("index.html")

#mapa

@app.route("/mapa")
def mapa():
    return render_template("mapa.html")

#SAC

@app.route("/duvidas")
def duvidas():
    return render_template("duvidas.html")

#configurações

@app.route("/configuracoes")
def configuracoes():
    return render_template("configuracoes.html")

#cadastro de usuário

@app.route("/cadastro-usuario", methods=["GET", "POST"])
def cadastro_usuario():
    if request.method == "POST":
        dados = {
            "nome": request.form.get("nome"),
            "email": request.form.get("email"),
            "senha": request.form.get("senha"),
            "confirmar_senha": request.form.get("confirmar_senha"),
            "perfil": request.form.get("perfil"),
            }
        
        #VALIDAÇÃO
        
        erros_lista = []
        #validando nome
        if not dados['nome']:
            erros_lista.append('O nome é obrigatório')
       #validando senha
        if not dados['senha']:
            erros_lista.append('A senha é obrigatória')
        if not dados['confirmar_senha']:
            erros_lista.append('Confirmar a senha é obrigatório')
        if len(dados['senha']) < 6:
            erros_lista.append('A senha deve ter pelo menos 6 caracteres')
        if dados['senha'] != dados['confirmar_senha']:
            erros_lista.append('As senhas não conferem')
        #verificando letra maiuscula SENHA
        qtd = 0
        for letra in dados['senha']:
            if (ord(letra)>=65) and (ord(letra)<=90):
                qtd += 1
        if qtd == 0:
            erros_lista.append('A senha deve conter pelo menos uma letra maiúscula')
        #validando email
        if not dados['email'] or '@' not in dados['email'] or dados['email'].count("@") != 1:
            erros_lista.append('E-mail invalido ou cadastrado')
        usuarios=models.carregar_usuarios()
        for usuario in usuarios:
            if usuario['email'] == dados['email']:
                erros_lista.append('E-mail invalido ou cadastrado')
                break
        #validando perfil
        if not dados['perfil']:
            erros_lista.append('Selecione o tipo de usuário')
        #printando os erros e validando o formulário
        if erros_lista:
            for erro in erros_lista:
                flash(erro, 'erro')
            return render_template('cadastro-usuario.html', nome=dados['nome'], email=dados['email'], perfil=dados['perfil'])
        else:
        #Salvando os dados e redirecionando
            flash('Cadastro efetuado com sucesso!', 'sucesso')
            models.salvar_usuario(dados["nome"], dados["email"], dados["senha"], dados["perfil"])
            return redirect(url_for("homepage"))

        
    return render_template("cadastro-usuario.html")

#login

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        dados = {

            "usuario": request.form["usuario"],
            "senha": request.form["senha"],
            }

        #task de validação aqui

        #task de armazenamento aqui

    return render_template("login.html")

#cadastro de ponto

@app.route('/cadastro-ponto', methods=['GET', 'POST'])
def cadastro_ponto():
    if 'usuario_id' not in session:
        flash('Você precisa estar logado para cadastrar um ponto!')
        return redirect(url_for('homepage'))
    if request.method == 'POST':
        ativo = True
        nome = request.form.get('nome')
        endereco = request.form.get('endereco')
        residuo = request.form.get('residuo')
        detalhe = request.form.get('detalhe')
        cep = request.form.get('cep')
        contato = request.form.get('contato')
        usuario_id = session['usuario_id']

        if not nome or not endereco or not residuo or not cep:
            flash('Preencha todos os campos obrigatórios.', 'erro')
            return redirect(url_for('cadastro_ponto'))
        
        models.salvar_ponto(ativo, nome, endereco, residuo, detalhe, cep, contato, usuario_id)
        flash('Ponto de coleta cadastrado com sucesso!')
        return redirect(url_for('cadastro_ponto'))
    return render_template('cadastro-ponto.html')

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    if 'usuario_id' not in session:
        flash('Você precisa estar logado para editar um ponto!', 'erro')
        return redirect(url_for('index'))
    pontos=models.ler_pontos()

    ponto_encontrado = None

    for ponto in pontos:
        if ponto['id'] == str(id):
            ponto_encontrado = ponto
            break
    if ponto_encontrado is None:
        return 'Esse ponto de coleta não existe.', 404

    if str(ponto_encontrado.get(usuario_id)) != str(session['usuario_id']):
        flash('Você não tem permissão para editar esse ponto!', 'erro')
        return redirect(url_for('index'))

    if request.method == 'POST':
        ativo=request.form.get('ativo') == 'True'
        nome=request.form.get('nome')
        endereco=request.form.get('endereco')
        residuo=request.form.get('residuo')
        detalhe=request.form.get('detalhe')
        cep=request.form.get('cep')
        contato=request.form.get('contato')

        if not nome or not endereco or not residuo or not cep:
            flash('Preencha todos os campos obrigatórios.', 'erro')
            return redirect(url_for('editar', id=id))

        models.atualizar_ponto(ativo, id, nome, endereco, residuo, detalhe, cep, contato)
        flash('Ponto de coleta atualizado com sucesso!', 'sucesso')
        return redirect(url_for('editar', id=id))

    return render_template('editar-ponto.html', ponto=ponto_encontrado)

@app.route('/logout')
def logout():
    if models.desconectar_usuario():
        flash("Conta desconectada com sucesso!", "sucesso")
    else: 
        flash("Nenhuma conta conectada", "erro")

    return redirect(url_for("homepage"))

