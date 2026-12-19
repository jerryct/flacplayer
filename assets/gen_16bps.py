for i in range(0, 15):
    a = []

    for j in range(0, 10000):
        value = i * 10000 + j

        left = value & 0xFFFF
        right = (~value) & 0xFFFF
        a.append(left & 0xFF)
        a.append((left >> 8) & 0xFF)
        a.append(right & 0xFF)
        a.append((right >> 8) & 0xFF)

    f = open("assets/16bps_part{}.bin".format(i), "wb")
    a_as_bytes = bytes(a)
    f.write(a_as_bytes)
