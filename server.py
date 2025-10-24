import socket
import threading

# Configuración
HOST = '127.0.0.1'  # localhost
PORT = 55555        # puerto del servidor

# Crear socket TCP
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
nicknames = []

# Enviar mensaje a todos
def broadcast(message):
    for client in clients:
        client.send(message)

# Manejar mensajes de un cliente
def handle(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()
            nickname = nicknames[index]
            broadcast(f"{nickname} ha salido del chat.".encode('utf-8'))
            nicknames.remove(nickname)
            break

# Aceptar nuevas conexiones
def receive():
    print("Servidor escuchando...")
    while True:
        client, address = server.accept()
        print(f"Conectado con {str(address)}")

        client.send("NICK".encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')
        nicknames.append(nickname)
        clients.append(client)

        print(f"Nickname del cliente: {nickname}")
        broadcast(f"{nickname} se ha unido al chat!".encode('utf-8'))
        client.send("Conectado al servidor.".encode('utf-8'))

        thread = threading.Thread(target=handle, args=(client,))
        thread.start()

receive()
