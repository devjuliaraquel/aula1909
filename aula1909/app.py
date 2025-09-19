from flask import Flask, render_template, abort

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/area_restrita')
def area_restrita():
    print('Tentativa de acesso a area restrita sem autenticação')
    abort(401)

@app.route('/painel_admin')
def painel_admin():
    print('tentativa de acesso ao painel de admim sem permissão')
    abort(403)

@app.errorhandler(404)
def pagina_nao_encontrada(error):
    return render_template('404.html'), 404

@app.errorhandler(401)
def nao_autorizado(error):
    return render_template('401.html'), 401

@app.errorhandler(403)
def acesso_proibido(error):
    return render_template('403.html'), 403



if __name__ == '__main__':
    app.run(debug=True)