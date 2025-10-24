import socket

# Configuración
HOST = '127.0.0.1'  # localhost
PORT = 55555        # puerto del servidor

# Crear socket TCP
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

