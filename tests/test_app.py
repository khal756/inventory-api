from app import app

def test_get_items():
    client = app.test_client()
    res = client.get('/items')
    assert res.status_code == 200


def test_add_item():
    client = app.test_client()
    res = client.post('/items', json={
        "name": "Pilau",
        "price": 200
    })
    assert res.status_code == 201