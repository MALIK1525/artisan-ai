from fastapi.testclient import TestClient
from api.index import app

client = TestClient(app)

def test_home():
    assert client.get('/').status_code == 200

def test_artists():
    r = client.get('/api/artists')
    assert r.status_code == 200 and len(r.json()) >= 3

def test_unknown_artist():
    assert client.get('/api/techniques/nope').status_code == 404

def test_simulate():
    r = client.post('/api/simulate', json={'artist':'vangogh','strokes':10})
    assert r.status_code == 200 and len(r.json()['strokes']) == 10
