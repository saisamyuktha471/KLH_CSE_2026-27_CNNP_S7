
"""
CNNP Skill 17
CRC and Broadcast-Storm Analysis
Offline simulation using standard Python 3.
"""

import sys

GENERATOR = "1011"


def divide(bits):
    work = list(bits)
    for i in range(len(bits) - 3):
        if work[i] == "1":
            for j in range(4):
                work[i + j] = str(
                    int(work[i + j]) ^ int(GENERATOR[j])
                )
    return "".join(work[-3:])


def encode(name):
    data = format(ord(name[0]), "08b")
    padded = data + "000"
    crc = divide(padded)
    return data, crc, data + crc


def receive(word, mask):
    received = "".join(
        str(int(a) ^ int(b)) for a, b in zip(word, mask)
    )
    return received, divide(received)


def crc_demo(name, mode):
    data, crc, word = encode(name)
    print("CNNP Skill 17 | Lab record:", name)
    print("Input:", name, " Data:", data, "Generator:", GENERATOR)
    print("CRC:", crc, " Transmitted word:", word)

    if mode == "encode":
        return

    masks = {
        "clean": "0" * len(word),
        "flip": "00010000000",
        "burst": "00001110000",
        "multiple": "00001011000"
    }

    if mode in masks:
        received, remainder = receive(word, masks[mode])
        print("Error mask:", masks[mode])
        print("Received word:", received)
        print("Remainder:", remainder)
        print("Error detected" if remainder != "000"
              else "No error detected")

    elif mode == "test":
        detected = 0
        for i in range(len(word)):
            mask = ["0"] * len(word)
            mask[i] = "1"
            _, rem = receive(word, "".join(mask))
            if rem != "000":
                detected += 1
        print("Single-bit errors detected:", detected, "of", len(word))


def topology(mode):
    links = {
        "line": ["AB", "BC", "CD"],
        "ring": ["AB", "BC", "CD", "DA"],
        "mesh": ["AB", "BC", "CD", "DA", "AC"],
        "tree": ["AB", "AC", "AD"]
    }[mode]

    hosts = {"A": 0, "B": 0, "C": 0, "D": 0}
    graph = {x: [] for x in hosts}

    for link in links:
        a, b = link
        graph[a].append(b)
        graph[b].append(a)

    current = [("A", None)]
    total = 0
    print("CNNP Skill 17 | Lab record:", "Sahiti")
    print("Active links:", " ".join(links))
    print("Round Arrivals Link sends Host copies Total sends")

    for r in range(1, 9):
        next_round = []
        arrivals = len(current)
        link_sends = 0
        host_copies = 0

        for node, previous in current:
            for neighbor in graph[node]:
                if neighbor != previous:
                    link_sends += 1
                    next_round.append((neighbor, node))
                    hosts[neighbor] += 1
                    host_copies += 1

        total += link_sends
        print(r, arrivals, link_sends, host_copies, total)

        current = next_round
        if not current:
            break

    print("Copies at hosts:", " ".join(
        f"{k}={v}" for k, v in hosts.items()
    ))
    print("Still circulating at cutoff" if current
          else "No copies in flight")


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 skill17.py Sahiti MODE")
        return

    name = sys.argv[1]
    mode = sys.argv[2]

    if mode in ["line", "ring", "mesh", "tree"]:
        topology(mode)
    elif mode == "compare":
        for item in ["line", "ring", "mesh", "tree"]:
            topology(item)
    else:
        crc_demo(name, mode)


if __name__ == "__main__":
    main()
