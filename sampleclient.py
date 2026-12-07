import socket
s = socket.socket()

port = 4444

s.connect(('192.168.1.137',port))

print(s.recv(1024))

s.close()