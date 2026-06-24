import socket, sys

def Main(hostname, port=8000):
    print('Conectando con el servidor', hostname, ':', port)
    clientsocket = socket.socket()
    try:
        clientsocket.connect((hostname, port))
    except ConnectionRefusedError:
        print('Error: conexion rechazada. Verifica que el servidor este en ejecucion y escuchando en ese host/puerto.')
        return
    except OSError as err:
        print('Error de red al conectar:', err)
        return

    message = input("->")
    while message != 'q':
        clientsocket.sendall(message.encode('utf-8'))
        data = clientsocket.recv(1024)
        print('Mensaje recibido: ', data.decode('utf-8'))
        message = input("->")
    clientsocket.close()

if __name__ == '__main__':
    target_host = '127.0.0.1'
    target_port = 8000

    if len(sys.argv) >= 2:
        target_host = sys.argv[1]
    if len(sys.argv) >= 3:
        target_port = int(sys.argv[2])

    Main(target_host, target_port)
