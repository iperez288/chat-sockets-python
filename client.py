import socket

# Configuración
HOST = '127.0.0.1'  # Dirección del servidor
PORT = 55555        # Debe coincidir con el del servidor

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.connect((HOST, PORT))

print("Username: ", end="")
username = input()

s.send(username.encode())

while True:

  print("Mensaje (press ENTER to exit): ", end="")
  mensaje = input()

  s.send(mensaje.encode())

  if mensaje == '':
    break



s.close()
