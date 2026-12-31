import heapq, json, socket
sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
sock.connect("/tmp/pytest-tar.sock")
top = []
for line in sock.makefile("r"):
    parts = line.strip().split("\t")
    if len(parts) == 2:
        heapq.heappush(top, (float(parts[0]), parts[1]))
        if len(top) > 5: heapq.heappop(top)
print(json.dumps(sorted(top, reverse=True), separators=(",", ":")))