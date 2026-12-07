type html\webcl# -*- coding: utf-8 -*-
import socket
import sys

if len(sys.argv) != 4:
    print("Uso: python webclient.py <server_host> <server_port> <filename>")
    sys.exit(1)

server_host = sys.argv[1]
server_port = int(sys.argv[2])
filename = sys.argv[3]

if not filename.startswith('/'):
    filename = '/' + filename

clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
clientSocket.connect((server_host, server_port))

request = "GET {} HTTP/1.1\r\nHost: {}:{}\r\n\r\n".format(filename, server_host, server_port)
clientSocket.send(request.encode('utf-8'))

response = b""
while True:
    chunk = clientSocket.recv(4096)
    if not chunk:
        break
    response += chunk

print(response.decode('utf-8', 'replace'))
clientSocket.close()
