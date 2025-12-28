import socket

# 192.168.0.1 = example IP address (private range)
# 135 = RPC endpoint mapper (do NOT send real RPC packets unless you know what you're doing)

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(("192.168.0.1", 135))

packet = b"TEST_PACKET_12345"
sock.send(packet)

