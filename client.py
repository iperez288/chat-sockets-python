import socket
import threading

# Configuración
HOST = '127.0.0.1'  # Dirección del servidor
PORT = 55555        # Debe coincidir con el del servidor

nickname = input("Elige tu nickname: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# Recibir mensajes
def receive():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == 'NICK':
                client.send(nickname.encode('utf-8'))
            else:
                print(message)
        except:
            print("Error en la conexión. Saliendo...")
            client.close()
            break

# Enviar mensajes
def write():
    while True:
        message = f'{nickname}: {input("")}'
        client.send(message.encode('utf-8'))

# Hilos para enviar y recibir simultáneamente
receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()
