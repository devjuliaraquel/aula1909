from flask import Flask, render_template, request, flash, redirect, url_for
app= Flask(__name__)
app.config['SECRET_KEY'] = 'uma-chave-secreta-muito-segura'

@app.route('/formulario', method =['GET', 'POST'])
def formulario():
    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        print(f'Dados recebidos do formulario: Nome={nome}, email = {email}')
        flash(f'Obrigado por se cadastrar, {nome}!', 'success')
        return redirect(url_for('formulario'))
    return render_template('formulario.html')