from flask import Flask, Response
from flask_restful import Api, Resource
from rutas import crear_rutas
app = Flask(__name__)
api = Api(app)

crear_rutas(api)

if __name__ == '__main__':
    app.run(port=8080, debug=True)

