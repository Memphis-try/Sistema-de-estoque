from flask import Flask, request, jsonify
import mysql.connector
from flask import render_template

conexao = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Josianelovell1@",
    database = "estoque_db"
)
cursor = conexao.cursor()

app = Flask(__name__)
estoque = []


cursor = conexao.cursor()

#interface
@app.route('/')
def home():
    return render_template('index.html')

#adicionar produtos
@app.route('/produtos', methods = ['POST'])
def adicionar_produto():
    data  = request.json
   
    sql = "insert into produtos (nome ,quantidade ,preco) values (%s, %s, %s)"
    valores = (data['nome'],data['quantidade'], data['preco'])
    cursor.execute(sql, valores)
    conexao.commit()
    return jsonify ({'mansagem': 'produto salvo no banco'})
#listar produto
@app.route('/produtos', methods = ['GET'])
def listar_produtos():
    cursor.execute('SELECT * FROM produtos')
    resultados = cursor.fetchall()
    lista = []
    for produto in resultados:
        lista.append({
            "id": produto[0],
            "nome": produto[1],
            "quantidade" : produto[2],
            "preco" : produto[3]
        })
    return jsonify(lista)
#atualizar produtos
@app.route('/produtos/<int:index>', methods = ['PUT'])
def atualizar_produto(index):
    estoque[index] = request.json
    return jsonify({'mensagem':'Produto atualizado'})
#deletar produtos
@app.route('/produto/<int:index>',methods = ['DELETE'])
def remover_produto(index):
    estoque.pop(index)
    return jsonify({'mensagem': 'Produto removido'})

if __name__ == '__main__':
    app.run(debug=True)
    


















