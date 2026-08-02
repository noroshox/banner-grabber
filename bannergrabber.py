import socket
url = input("IP/URL: ")
port = int(input("Port: "))
print(f"Scanning... {url}")
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(1)
result = s.connect_ex((url, port))
if result == 0:
    if port == 80:
        request = f"GET / HTTP/1.1\r\nHost: {url}\r\nConnection: close\r\n\r\n"
        s.send(request.encode())
        answer = s.recv(1024)
        print(url)
        print(f"Port: {port}")
        print("[+] OPEN")
        print("Banner:")
        print(answer.decode())
        s.close()
    else:
        try:
            answer = s.recv(1024)
            print(url)
            print(f"Port: {port}")
            print("[+] OPEN")
            print("Banner:")
            print(answer.decode())
            s.close()
        except socket.timeout:
            print("No banner")
            s.close()
elif result != 0:
    print("[-] Port closed")
else:
    print("Invalid IP or Port")
