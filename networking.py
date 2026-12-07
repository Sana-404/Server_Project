import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0)
port = 4444

s.bind(('',port))

s.listen(5)
print("Socket created!\nNow listening on port ", port)

while True:
    
    client ,addr = s.accept()
    print("connected to: ", addr)
    
    client.send("Connection established successfully!".encode())
    client.close()