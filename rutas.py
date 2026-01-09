from recursos import *

def crear_rutas(api):
    api.add_resource(Holi, '/holi')
    api.add_resource(PantallaInicio, '/')
    api.add_resource(Login, '/login')
    api.add_resource(Signup, '/signup')