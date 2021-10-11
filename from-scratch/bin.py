#!/usr/bin/env python3

from struct import pack, unpack

class BinPacker:
    def __init__(self):
        self.bits = []

    def int32(self, int):
        self.bits.append([self.int_to_bits(int, 32), int])
        return self

    def int16(self, int):
        self.bits.append([self.int_to_bits(int, 16), int])
        return self

    def int8(self, int):
        self.bits.append([self.int_to_bits(int, 8), int])
        return self

    def int(self, int, bit_count):
        self.bits.append([self.int_to_bits(int, bit_count), int])
        return self

    def add_bits(self, bits):
        self.bits.append([bits, bits])
        return self

    def pack(self):
        flattened = self.flattened_bits()
        str = "".join(flattened)
        chunks = self.chunk(str)
        rev = list(map(lambda x: x[::-1], chunks))
        ints = list(map(lambda x: int(x, 2), rev))
        packed = pack("B"*len(ints), *ints)
        print(packed)
        return packed

    def chunk(self, str):
        n = 8
        chunks = [str[i:i+n] for i in range(0, len(str), n)]
        return chunks

    def flattened_bits(self):
        a = list(map(lambda el: el[0], self.bits))
        return self.flatten(a)

    def flatten(self, arr):
        result = [item for sublist in arr for item in sublist]
        return result

    def int_to_bits(self, int, bit_count):
        bits = []
        for _ in range(bit_count):
            bits.append(int & 0x1)
            int >>= 1
        return "".join(map(lambda x: str(x), bits))

    def debug(self):
        print(self.bits)


class BinUnpacker:
    def __init__(self, packed):
        unpacked = list(unpack("B"*len(packed), packed))
        self.bits = unpacked

    def int32(self):
        return self.int(32)

    def int16(self):
        return self.int(16)

    def int8(self):
        return self.int(8)

    def bits(self, count):
        bits = self.bits[0:count]
        self.bits = self.bits[count:-1]
        return bits

    def peek(self, n):
        return self.bits[0:n]

    def int(self, bit_count):
        byte_count = bit_count // 8
        bits, self.bits = self.bits[:byte_count], self.bits[byte_count:]

        print(bits)
        print(self.bits)
        print(bits[::-1])

        bits[::-1]:


# packer = BinPacker()
# packed = packer.int32(100).pack()
# print(packed)

