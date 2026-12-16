from fastapi import FastAPI
app=FastAPI(title='Termux-Packages')
@app.get('/api/health')
def h(): return {'status':'ok','node':'Termux-Packages'}
