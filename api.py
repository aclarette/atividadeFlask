from flask import Flask, request, jsonify, render_template
import dados

biblioteca = dados.carregar_do_arquivo()

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return render_template ('index.html')

@app.route('/biblioteca')
def biblio():
    return render_template ('biblioteca.html', meuhtml=biblioteca, meunome='Antonio')

@app.route('/biblioteca', methods=['GET', 'POST'])
def interface_web():
    if request.method == 'POST':
        acao = request.form.get('acao')
        if acao == 'deletar':
            isbn = request.form.get('isbn')
            response = deletar_livro(isbn)
            if response == True:
                biblioteca = dados.carregar_do_arquivo()
                return render_template('biblioteca.html', biblioteca=biblioteca)
            else:
                return "Livro não localizado", 404
    biblioteca = dados.carregar_do_arquivo()
    return render_template('biblioteca.html', biblioteca=biblioteca)

@app.route('/api/biblioteca', methods=['GET', 'POST'])
@app.route('/api/biblioteca/<isbn>', methods=['GET', 'DELETE', 'PUT'])
def func_biblioteca(isbn=None):
    if request.method == 'GET':
        if isbn:
         if isbn == l['isbn']:
            resultados = [l for l in biblioteca if isbn == l['isbn']]
            if resultados:
                return resultados
            else:
                return "Nenhum livro encontrado"
        else:
            return jsonify(biblioteca)

    elif request.method == 'POST':
        novo_livro = request.get_json()
        biblioteca.append(novo_livro)
        dados.salvar_no_arquivo(biblioteca)
        return "Livro salvo", 201

    elif request.method == 'DELETE':
        for l in biblioteca:
                biblioteca.remove(l)
                dados.salvar_no_arquivo(biblioteca)
                return "livro apagado"
        else:
            return "Nenhum livro encontrado"

    elif request.method == 'PUT':
        alteracoes = request.get_json()

        for livro in biblioteca:
            if isbn == livro['isbn']:
                print(livro['isbn'])
                for key, value in alteracoes.items():
                    livro[key] = value
                dados.salvar_no_arquivo(biblioteca)
                return 'dado alterado com sucesso', 220
        return "Solicitação Inválida", 404
    else:
        return 404

if __name__ == "__main__":
    app.run(debug=True)