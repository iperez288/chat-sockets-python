import socket

# Configuración
HOST = '127.0.0.1'  # localhost
PORT = 55555        # puerto del servidor

# Crear socket TCP
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))

s.listen()
print(f"Servidor escuchando en {HOST}:{PORT}...")

while True:

  client_socket, client_address = s.accept()
  print(f"Conexion aceptada desde {client_address}")
  username = client_socket.recv(1024)

  while True:

    data = client_socket.recv(1024)

    if not data:
      break

    print(f"{username.decode()}: {data.decode()}")

  client_socket.close()

s.close()
