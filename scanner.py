import socket
import sys

target = sys.argv[1]
ports = [21, 22, 25, 53, 80, 110, 143, 443, 3306]

print(f"\nScanning target: {target}")
print("-" * 40)

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((target, port))

    if result == 0:
        print(f"Port {port} OPEN")

        if port == 80 or port == 443:
            try:
                s.send(b"HEAD / HTTP/1.1\r\nHost: example.com\r\n\r\n")
                banner = s.recv(1024).decode(errors="ignore")
                print("Service Info:", banner.split("\n")[0])
            except:
                pass

    s.close()