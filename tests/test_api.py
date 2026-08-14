from fastapi.testclient import TestClient
from app.main import app, store

client=TestClient(app)

def test_health():
    r=client.get('/health'); assert r.status_code==200

def test_bruteforce_rule():
    store.events.clear(); store.alerts.clear(); store.failed.clear(); store.next_alert_id=1
    for i in range(5):
        r=client.post('/events',json={'source':'sshd','event_type':'login_failed','src_ip':'192.0.2.10','username':'admin'})
        assert r.status_code==200
    assert client.get('/alerts').json()[0]['rule_id']=='AUTH-001'
