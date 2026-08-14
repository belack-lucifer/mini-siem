from fastapi import FastAPI
from .models import Event
from .store import Store

app=FastAPI(title='Mini SIEM', version='1.0.0')
store=Store()

@app.get('/health')
def health(): return {'status':'ok','events':len(store.events),'alerts':len(store.alerts)}

@app.post('/events')
def ingest(event:Event):
    alerts=store.ingest(event)
    return {'accepted':True,'alerts_created':len(alerts),'alerts':alerts}

@app.get('/events')
def events(limit:int=100): return list(store.events)[-max(1,min(limit,1000)):]

@app.get('/alerts')
def alerts(severity:str|None=None):
    data=store.alerts
    if severity: data=[a for a in data if a.severity==severity]
    return data
