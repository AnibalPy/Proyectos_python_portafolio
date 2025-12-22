
# Scanner de Puertos en Python

import socket

ip = input("Ingresa la dirección IP o el nombre del host a escanear: ")


for puerto in range(1, 65535):


    # Crear un socket ipv4 y tipo de socket TCP
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)  # Establece un tiempo de espera de 5 segundos
    resultado = sock.connect_ex((ip, puerto))  # Conecta al puerto  

    if resultado == 0:
        print(f"Puerto {puerto}: Abierto")
        sock.close()
    else:
        print(f"Puerto {puerto}: Cerrado")
        
