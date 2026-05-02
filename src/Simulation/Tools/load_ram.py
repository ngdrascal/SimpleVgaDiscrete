"""This script is used to load the RAM with data from a file. It sends a command to the Digital 
   simulator to start loading the RAM with the specified file."""
import socket
import struct

HOST = "127.0.0.1"  # Standard loopback interface address (localhost)
PORT = 41114        # port for Digial simulator

def send_request(command, args):
    """Send a command request to the Digital simulator and print the response."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        # open the connection
        s.connect((HOST, PORT))

        # read the command
        command = command + ":"
        if args is not None:
            command = command + args

        data = bytearray(command, "utf8")
        length = len(data)
        s.sendall(struct.pack("!H", length))
        s.sendall(data)

        # read the response
        utf_length = struct.unpack('>H', s.recv(2))[0]
        response = s.recv(utf_length)
        print(response.decode())

send_request("start", r"D:\repos\SimpleVgaFpga\src\Digital\Data\RAM_text.dat")
