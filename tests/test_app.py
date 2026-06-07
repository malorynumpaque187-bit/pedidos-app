import pytest
from app import app

# ============================================================
# FIXTURE: Cliente de pruebas
# ============================================================

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home(client):
    r = client.get('/')
    assert r.status_code == 200

def test_crear_pedido(client):
    r = client.post('/pedidos', json={
        'cliente': 'Juan Pérez',
        'producto': 'Laptop',
        'cantidad': 1,
        'direccion': 'Calle 123 Bogotá'
    })
    assert r.status_code == 201
    assert r.get_json()['estado'] == 'Pendiente'

def test_listar_pedidos(client):
    r = client.get('/pedidos')
    assert r.status_code == 200

def test_actualizar_estado(client):
    client.post('/pedidos', json={
        'cliente': 'Ana López',
        'producto': 'Mouse',
        'cantidad': 2,
        'direccion': 'Carrera 45'
    })
    r = client.patch('/pedidos/1', json={'estado': 'En Proceso'})
    assert r.status_code == 200
    assert r.get_json()['estado'] == 'En Proceso'