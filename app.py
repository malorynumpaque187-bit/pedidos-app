

from flask import Flask, jsonify, request
from datetime import datetime

# ── Crear la aplicación

# Creamos una instancia de Flask
app = Flask(__name__)

# ── Base de datos en memoria 
pedidos = []
contador_id = 1

# ============================================================
# ENDPOINT 1: Crear un nuevo pedido
# Método HTTP: POST
# URL: /pedidos
# ============================================================

@app.route('/pedidos', methods=['POST'])
def crear_pedido():
    global contador_id
    data = request.get_json()
    pedido = {
        'id': contador_id,
        'cliente': data.get('cliente'),
        'producto': data.get('producto'),
        'cantidad': data.get('cantidad'),
        'direccion': data.get('direccion'),
        'estado': 'Pendiente',
        'fecha': datetime.now().strftime('%Y-%m-%d %H:%M')
    }
    pedidos.append(pedido)
    contador_id += 1
    return jsonify(pedido), 201

# ============================================================
# ENDPOINT 2: Listar todos los pedidos
# Método HTTP: GET
# URL: /pedidos
# URL con filtro: /pedidos?estado=Pendiente
# ============================================================

@app.route('/pedidos', methods=['GET'])
def listar_pedidos():
    estado = request.args.get('estado')
    resultado = pedidos
    if estado:
        resultado = [p for p in pedidos if p['estado'] == estado]
    return jsonify(resultado), 200

# ============================================================
# ENDPOINT 3: Actualizar el estado de un pedido
# Método HTTP: PATCH
# URL: /pedidos/1  (donde 1 es el ID del pedido)
# ============================================================

@app.route('/pedidos/<int:id>', methods=['PATCH'])
def actualizar_estado(id):
    estados_validos = ['Pendiente', 'En Proceso', 'Enviado', 'Entregado']
    data = request.get_json()
    nuevo_estado = data.get('estado')
    if nuevo_estado not in estados_validos:
        return jsonify({'error': 'Estado no válido'}), 400
    for pedido in pedidos:
        if pedido['id'] == id:
            pedido['estado'] = nuevo_estado
            return jsonify(pedido), 200
    return jsonify({'error': 'Pedido no encontrado'}), 404

# ============================================================
# ENDPOINT 4: Página de inicio (health check)
# Método HTTP: GET
# URL: /
# ============================================================

@app.route('/')
def home():
    return jsonify({'mensaje': 'API de Gestión de Pedidos funcionando'})

if __name__ == '__main__':
    app.run(debug=True)