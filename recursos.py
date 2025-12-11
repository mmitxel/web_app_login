from flask import Response, make_response, render_template
from flask_restful import Resource

class Holi(Resource):
    def get(self):
        return 'hola perro'

class PantallaInicio(Resource):
    def get(self):
        content = render_template('index.html')
        return make_response(content)
        #return Response('Página de Inicio 😭', content_type="text/plain; charset=utf-8")
