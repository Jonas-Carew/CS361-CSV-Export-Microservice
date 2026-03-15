
import zmq

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5556")

ERRORS = [
    "Invalid format",
    ]

def error(err_num):
    socket.send_string("ERROR: " + ERRORS[err_num])

while True:
    name = socket.recv_string()
    lists = socket.recv_pyobj()

    if (len(lists) < 1):
        error(0)
        continue
    if (len(lists[0]) < 1):
        error(0)
        continue
    with open(name, 'w') as file:
        for row in lists:
            for item in row:
                file.write(item)
                file.write(",")
            file.write("\n")
    socket.send_string("WRITTEN")

