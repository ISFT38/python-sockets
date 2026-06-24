import socket
import sys

def Main(hostname='0.0.0.0', port=8000):
    serversocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serversocket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    serversocket.bind((hostname, port))
    serversocket.listen(1)

    print('Puerto abierto', hostname, ':', port)
    (clientsocket, address) = serversocket.accept()
    print('Aceptando conexion desde', address)

    while True:
        data = clientsocket.recv(1024)
        if not data:
            break
        sdata = data.decode('utf-8')
        print("Desde el usuario conectado:", sdata)
        supper = sdata.upper()
        print("Enviando:", supper)
        clientsocket.sendall(supper.encode('utf-8'))
    clientsocket.close()
    serversocket.close()

if __name__ == '__main__':
    bind_host = '0.0.0.0'
    bind_port = 8000

    if len(sys.argv) >= 2:
        bind_host = sys.argv[1]
    if len(sys.argv) >= 3:
        bind_port = int(sys.argv[2])

    Main(bind_host, bind_port)
