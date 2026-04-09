from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def principal():
    return render_template('index.html')

@app.route('/contactos')
def contactos():
    return render_template('contactos.html')

@app.route('/curiosidades')
def curiosidades():
    return render_template('curiosidades.html')

@app.route('/habilidades')
def habilidades():
    return render_template('habilidades.html')

if __name__ == '__main__':
    app.run(debug=True, port=3500)