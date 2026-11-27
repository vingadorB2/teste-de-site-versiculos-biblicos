import random
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio_da_biblia():
    return '''<h1>Bem vindo a Biblia aleatoria!</h1>
    <p> Neste site, você pode encontrar alguns versiculos aleatórios de cada livro da biblia!</p>
    <hr>
    <p> este é um site de treinamento, aprendendo a criar sites simples e facil</p>
    <a href= '/Creditos' > Creditos de criação</a>
    <hr>
    <a href = '/Matheus' > Versiculos de Matheus</a>
    <hr>
    <a href = '/Marcos' > Versiculos de Marcos </a>
    <hr>
    <a href = '/João' > Versiculos de João </a>
    <hr>
    <a href = '/Apocalipse' > Versiculos de Apocalipse </a>
    <hr>
    <a href = '/Salmos' > Versiculos de Salmos </a> '''

@app.route("/Creditos")
def creditos_ao_criador():
    return '''<h1> Bem vindo a aréa de creditos!</h1>
    <hr>
    <h3> Não existe muita coisa aqui, afinal, é um site texte, mas para ter coisas, acho que seria interessante colocar isso
    <hr>
    <hr>
    <hr>
    <hr>
    <p> Criador(a)|desenvolvedor(a)|programador(a): Cássio Carvalho Campos </p>
    <p> Orientador(a)/professor(a)/: Mônica </p>
    <p> Corretor(a)/auxiliador(a): ChatGPt & Gemini
    <hr>
    <a href = '/' > Retorno</a>'''

@app.route("/Matheus")
def versiculos_de_matheus():
    texto_matheus = [
        " Capitulo 4; versiculo 1: 'Jesus foi conduzido pelo Espirito Santo até o deserto, a fim de ser tentado pelo diabo' ",
        " Capitulo 19; versiculo 21: 'Jesus lhe respondeu: Se você quer ser perfeito, vá, venda seus bens, doe aos pobres, e terá um tesouro dos céus. Depois. venha e me siga' '",
        " Capitulo 27; versiculo 1: 'Quando chegou o amanhecer, todos os chefes dos sarcedotes e anciãos do povo convocaram uma reunião para condenar Jesus à morte' ",
        " Capitulo 9; versiculo 2: 'Eis que levaram a ele um paralítico deitado na maca. Vendo a fé que els tinham, Jesus disse ao paralítico 'Coragem, filho! Seus pecados estão perdoados' '",
        " Capitulo 14; verisuculo 28: 'Então Pedro lhe pediu: 'Senhor, se és tu, manda-me ir ao teu encontro caminhando sobre as águas' '"
    ]

    livro_de_matheus = random.choice(texto_matheus)
    return f''' <h1> Versiculos de matheus </h1>
    <p> {livro_de_matheus}</p> '''


@app.route("/Marcos")
def versiculos_de_marcos():
    texto_marcos = [
        "Capitulo 2; versiculo 9: 'o que é mais facil? Dizer ao paralítico 'seus pecados estão perdoados', ou dizer: 'levante-se, pegue sua maca e ande'?'",
        "Capitulo 9; versiculo 24: ' Imediatamente o pai do menino gritou: 'Eu creio! Ajuda-me na minha falta de fé.",
        "Capitulo 14; versiculo 39: 'E, afastando-se de novo, rezava dizendo a mesma coisa.'",
        "Capitulo 9; versiculo 43: ' Se a sua mão é motivo  de escandalo para você, corte-a.É melhor entrar na vida multilado, do que, tendo as duas mãos, no inferno."
    ]
    return '''<h1> Versiculos de marcos </h1>'''

@app.route("/João")
def versiculos_de_joao():
    return '''<h1> Versiculos de joão </h1>'''

@app.route("/Apocalipse")
def versiculos_de_apocalipse():
    return '''<h1> Versiculos de apocalipse </h1>'''

@app.route("/Salmos")
def versiculos_de_salmos():
    return '''<h1> Versiculos de salmos </h1>'''

app.run(debug=True)
