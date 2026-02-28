from flask import Response, make_response, render_template, request, redirect
from flask_restful import Resource

class Holi(Resource):
    def get(self):
        return 'hola perro'

class PantallaInicio(Resource):
    def get(self):
        content = render_template('index.html')
        return make_response(content)
        #return Response('Página de Inicio 😭', content_type="text/plain; charset=utf-8")

class Login(Resource):
    def get(self):
        content = render_template('login.html')
        return make_response(content)

    def post(self):
        datos = request.form.to_dict()
        if datos.get('username') == 'admin@a.com' and datos.get('password') == '123':
            content = render_template('session.html')
            return make_response(content)
        else:
            return 'Sesion incorrecta'


class Signup(Resource):
    def get(self):
        content = render_template('signup.html')
        return make_response(content)


    def post(self):
        datos = request.form.to_dict()
        print(datos)
        return redirect('/login')