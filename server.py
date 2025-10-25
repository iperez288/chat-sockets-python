import socket, os, signal

# Configuración
HOST = '127.0.0.1'  # localhost
PORT = 55555        # puerto del servidor

# Crear socket TCP

# signal.signal(signal.SIGCHLD, signal.SIG_IGN)

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))

s.listen(5)

while True:

  client_socket, client_address = s.accept()

  pid = os.fork()

  if pid == 0: #Proceso hijo
    s.close()
    username = client_socket.recv(1024)

    print(f"\n{username.decode()} joined the chat...\n")

    while True:

      data = client_socket.recv(1024)

      if not data:
        print(f"\n{username.decode()} left the chat...\n")
        exit(0)


      print(f"{username.decode()}: {data.decode()}")


  client_socket.close()

s.close()
