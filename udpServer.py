import socket

def Main():
    hostname = '0.0.0.0'
    port = 8001

    serversocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    serversocket.bind((hostname, port))

    print('Puerto abierto', hostname, ':', port)

    while True:
        data, address = serversocket.recvfrom(1024)
        sdata = data.decode('utf-8')
        print("Mensaje desde", address)
        print("Mensaje recibido:", sdata)
        supper = sdata.upper()
        print("Enviando:", supper)
        serversocket.sendto(supper.encode('utf-8'), address)
    serversocket.close()

if __name__ == '__main__':
    Main()
