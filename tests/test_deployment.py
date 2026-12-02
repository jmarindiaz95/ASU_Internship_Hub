from contextlib import contextmanager

from hub import api, db
from hub.config import trusted_hosts


def test_render_hostname_is_allowed_and_other_hosts_are_rejected(monkeypatch):
    monkeypatch.setenv('RENDER_EXTERNAL_HOSTNAME','asu-test.onrender.com')
    monkeypatch.delenv('TRUSTED_HOSTS',raising=False)
    app=api.create_app()
    with app.test_client() as client:
        for host in ('localhost','127.0.0.1','asu-test.onrender.com'):
            assert client.get('/static/css/style.css',base_url='https://'+host).status_code==200
        assert client.get('/static/css/style.css',base_url='https://untrusted.example').status_code==400


def test_custom_hosts_extend_local_and_render_hosts(monkeypatch):
    monkeypatch.setenv('RENDER_EXTERNAL_HOSTNAME','asu-test.onrender.com')
    monkeypatch.setenv('TRUSTED_HOSTS',' jobs.example.edu, localhost, ')
    assert trusted_hosts()==['localhost','127.0.0.1','asu-test.onrender.com','jobs.example.edu']


def test_https_refresh_accepts_same_origin_and_rejects_other_origins(monkeypatch):
    monkeypatch.setenv('RENDER_EXTERNAL_HOSTNAME','asu-test.onrender.com')
    started=[]
    class Thread:
        def __init__(self,**kwargs): pass
        def start(self): started.append(True)
    monkeypatch.setattr(api.threading,'Thread',Thread)
    monkeypatch.setattr(api,'REFRESH_LOCK',type('Lock',(),{'locked':lambda self:False})())
    with api.create_app().test_client() as client:
        response=client.post('/api/refresh',base_url='https://asu-test.onrender.com',
            headers={'Origin':'https://asu-test.onrender.com','X-Hub-Request':'1'})
        assert response.status_code==202 and started==[True]
        assert client.post('/api/refresh',base_url='https://asu-test.onrender.com',
            headers={'Origin':'https://other.example','X-Hub-Request':'1'}).status_code==403


def test_database_initialization_enables_postgis_before_tables(monkeypatch):
    statements=[]
    class Connection:
        def execute(self,statement): statements.append(statement)
    @contextmanager
    def connection(): yield Connection()
    monkeypatch.setattr(db,'connect',connection)
    db.initialize()
    assert statements[0]=='CREATE EXTENSION IF NOT EXISTS postgis'
    assert 'CREATE SCHEMA IF NOT EXISTS internship_hub' in statements[1]
