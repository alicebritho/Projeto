#ColetaJP

![Homepage]

## Descrição do projeto

O ColetaJP é uma plataforma web desenvolvida para facilitar a localização, o cadastro e a avaliação de pontos de coleta. O sistema permite que visitantes explorem a listagem de pontos com filtros por região e tipo de coleta, enquanto usuários autenticados podem gerenciar seus próprios pontos de coleta e registrar avaliações.

## Funcionalidades

- [x] Visualização da página inicial com os principais recursos do sistema
- [x] Cadastro e autenticação de usuários (login e logout)
- [x] Listagem geral de pontos de coleta
- [ ] Listagem com filtros por região e tipo de coleta
- [x] Visualização de detalhes dos pontos de coleta
- [x] Cadastro, edição e inativação de pontos de coleta
- [ ] Visualização e edição de perfil do usuário
- [ ] Avaliação de pontos de coleta 

## Casos de uso

![Diagrama de Casos de Uso]

## Arquitetura do projeto

![Arquitetura em MVC]

## Tecnologias utilizadas

- HTML5
- CSS3
- Font Awesome
- Python
- Flask
- Arquivos CSV

## Como executar o projeto

1. Clone o repositório

```bash
git clone [https://github.com/alicebritho/Projeto.git](https://github.com/alicebritho/Projeto.git)
```

2. Entre na pasta

```bash
cd Projeto
```

3. Crie um ambiente virtual

Windows:

```bash
python -m venv .venv
```

Ative:

```bash
.venv\Scripts\activate
```

4. Instale as dependências

```bash
pip install -r requirements.txt
```

5. Execute o projeto

```bash
python app.py
```

6. Abra o navegador em

```text
[http://127.0.0.1:5000](http://127.0.0.1:5000)
```