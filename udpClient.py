import socket, sys

def Main(hostname):
    port = 8002

    server = (hostname, 8001)
    print('Conectando con el servidor', hostname)

    datagramsocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    datagramsocket.bind(('0.0.0.0', port))

    message = input("->")
    while message != 'q':
        datagramsocket.sendto(message.encode('utf-8'), server)
        data, address = datagramsocket.recvfrom(1024)
        print('Mensaje recibido: ', data.decode('utf-8'))
        message = input("->")
    datagramsocket.close()

if __name__ == '__main__':
    if len(sys.argv) != 2:
        Main('127.0.0.1')
    else:
        Main(sys.argv[1])
