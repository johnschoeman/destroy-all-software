#!/usr/bin/env python3

from struct import pack, unpack
import binascii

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
        bitstr = "".join(flattened)
        chunks = list(map(lambda x: x.ljust(8, "0"), self.chunk(bitstr)))
        ints = list(map(lambda x: int(x, 2), chunks))

        return self.mypack(ints)


        # packedbytes = bytes(ints)
        # print(packedbytes)

        # myhex = binascii.hexlify(packedbytes)
        # print(f"packed: {str(myhex)}")
        # return str(myhex)
        # return myhex

        # mystr = binascii.b2a_base64(packedbytes)
        # print(mystr)
        # return str(mystr)

        # packed = pack("B"*len(ints), *ints)
        # # return str(packed)
        # print(f"packed: {packed}")
        # packedstr = packed.decode("cp1252")
        # print(f"strpacked: {packedstr}")
        # print(packedstr.encode("cp1252"))
        # return packedstr

    def mypack(self,ints):
        return "".join(chr(i) for i in ints)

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
        return "".join(map(lambda x: str(x), bits[::-1]))

    def debug(self):
        print(self.bits)
        print(self.pack())


class BinUnpacker:
    def __init__(self, packed):
        print("-----------")
        # print(packed)
        # encoded = packed.encode("ascii")
        # print(encoded)
        # encoded = packed.encode("cp1252")
        # print(f"encoded: {encoded}")
        # unpacked = list(unpack("B"*len(packed), packed))
        # unpacked = list(unpack("B"*len(encoded), encoded))
        # print(f"unpacked: {unpacked}")
        ints = self.unpack(packed)
        binary_bytes = list(map(lambda byte: "{0:b}".format(byte).zfill(8), ints))
        bitstr = "".join(binary_bytes)
        bits = [bit for bit in bitstr]

        # print(packed)
        # b = bytes.fromhex(packed)
        # print(b)
        # foo = binascii.unhexlify(packed).decode()

        print(f"bits: {bits}")

        self.bits = bits

    def unpack(self, chars):
        return [ord(c) for c in chars]

    def int32(self):
        return self.int(32)

    def int16(self):
        return self.int(16)

    def int8(self):
        return self.int(8)

    def get_bits(self, count):
        bits = self.bits[0:count]
        self.bits = self.bits[count:]
        return "".join(bits)

    def peek(self, n):
        return "".join(self.bits[0:n])

    def int(self, bit_count):
        # print("".join(self.bits))
        bits, nextbits = self.bits[:bit_count], self.bits[bit_count:]
        # print("".join(nextbits))
        self.bits = nextbits
        bitstr = "".join(bits)
        # print("bitstr")
        # print(bitstr)
        i = int(bitstr, 2)
        return i

    def debug(self):
        return "".join(self.bits)


# packer = BinPacker()
# packer.int32(7)
# packer.int8(4)
# packer.add_bits("1111")
# print(packer.debug())
# packer.int8(8)
# print(packer.debug())
# packer.add_bits("01010101")
# print(packer.debug())
# packed = packer.pack()
# print(packed)

# unpacker = BinUnpacker(packed)
# data_length = unpacker.int32()
# print(data_length)
# a = unpacker.int8()
# print(a)
# bitsa = unpacker.get_bits(a)
# print(bitsa)
# b = unpacker.int8()
# print(b)
# bitsb = unpacker.get_bits(b)
# print(bitsb)


