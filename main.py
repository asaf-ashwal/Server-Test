from fastapi import FastAPI
from functions.cipher import cheaser_crypt
from functions.fence import fence_crypt,fence_decrypt
import uvicorn

app = FastAPI()

# port = 5000
# host = 'localhost'

@app.get('/test')
def test():
    return { 'msg': 'hi from test'}

@app.get('/test/{name}')
def test(name):
    return { 'msg': name}



@app.get('/fence/encrypt/')
def fence_encrypt(text):
    return fence_crypt(text)

@app.post('/fence/decrypt')
def fence_decrypt(user: dict):
    return fence_decrypt(user['text'])
    


@app.post('/caesar')
def Caesar_cipher_endpoint(user: dict):
    # print(user)
    return cheaser_crypt(user['text'],user['offset'],user['mode'])

uvicorn.run(app , host = 'localhost' , port = 8001)