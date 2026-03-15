
import zmq

context = zmq.Context()
socket = context.socket(zmq.REQ)
socket.connect("tcp://localhost:5556")

lists = [["a","b","c"],
         ["d","e","f"],
         ["g","h","i"]]

socket.send_string("test.csv",zmq.SNDMORE)
socket.send_pyobj(lists)
written = socket.recv_string()

