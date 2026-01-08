from fastapi import FastAPI
app = FastAPI(title='KPI Metrics API')

@app.get('/health')
def health_check():
    return {'status': 'ok'}