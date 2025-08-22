def checkerboard():
    for i in range(8):
        print("".join(["#" if (i+j) % 2 == 0 else "." for j in range(8)]))
checkerboard()
