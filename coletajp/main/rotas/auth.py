from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import check_password_hash
from .. import models
auth_bp = Blueprint('auth_bp', __name__, template_folder='templates')

@auth_bp.route('/', methods=["GET", "POST"])
def login():
    if request.method == "POST":
        dados = {

            "email": request.form.get("email").strip(),
            "senha": request.form.get("senha"),
            }
        #task de validação aqui
        usuarios = models.carregar_usuarios()
        for usuario in usuarios:
            if usuario['email'] == dados['email']:
                if check_password_hash(usuario['senha'], dados['senha']):
                    session['usuario_id']= usuario['id']
                    session['usuario_nome']= usuario['nome']
                    flash('Login realizado com sucesso!', 'sucesso')
                    
                    return redirect(url_for('homepage'))
                else:
                    flash('E-mail ou senha incorretos', 'erro')
                    return render_template('login.html', email=dados['email'])
            else:
                flash('E-mail ou senha incorretos', 'erro')
                return render_template('login.html', email=dados['email'])
    return render_template('login.html')