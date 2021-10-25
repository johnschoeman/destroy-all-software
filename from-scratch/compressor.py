#!/usr/bin/env python3

# N
# (7)
# |    \
# N    L
# (3)  (c,4)
# |   \
# L     L
# (a,1) (b,2)

# abbccc -> 00 0101 1111

from collections import namedtuple
from functools import reduce
from numpy import *
import sys

from bin import BinPacker, BinUnpacker

Node = namedtuple("Node", "left right count")
Leaf = namedtuple("Leaf", "byte count")
TableRow = namedtuple("TableRow", "byte bits")

def build_tree(data):
    bytes = bytearray(data.encode())
    unique_bytes = uniq(bytes)

    def make_leaf(byte):
        return Leaf(byte, bytes.count(byte))

    def by_count(n):
        return n.count

    nodes = list(map(make_leaf, unique_bytes))

    while len(nodes) > 1:
        node1 = min_by(by_count, nodes)
        node2 = min_by(by_count, nodes)
        nodes.append(Node(node1, node2, node1.count + node2.count))

    result = nodes[0]
    match result:
        case Node():
            return result
        case Leaf():
            return Node(result, None, result.count)

def build_table(node, path=[]):
    match node:
        case Node():
            return build_table(node.left, path + ["0"]) + build_table(node.right, path + ["1"])
        case Leaf():
            return [TableRow(node.byte, "".join(path))]

def lookup_byte(table, byte):
    for row in table:
        if row.byte == byte:
            return row.bits


def uniq(l):
    result = []
    for x in l:
        if x not in result:
            result.append(x)
    return result

def min_by(f, l):
    result = l[0]
    for el in l:
        if f(el) < f(result):
            result = el
    l.remove(result)
    return result


def compress(data):
    tree = build_tree(data)
    table = build_table(tree)
    packer = BinPacker()

    data_length = len(data)
    bytes = bytearray(data.encode())

    packer.int32(data_length)
    pack_table(table, packer)

    for i, byte in enumerate(bytes):
        bits = lookup_byte(table, byte)
        packer.add_bits(bits)

    return packer.pack()

def decompress(data):
    # print(data)
    unpacker = BinUnpacker(data)
    data_length = unpacker.int32()
    table = unpack_table(unpacker)

    result = []
    for _ in range(data_length):
        next_byte = consume_next(table, unpacker)
        char = chr(next_byte)
        result.append(char)

    return "".join(result)

def pack_table(table, packer):
    packer.int8(len(table) - 1)
    for _, row in enumerate(table):
        packer.int8(row.byte)
        packer.int8(len(row.bits))
        packer.add_bits(row.bits)

def unpack_table(unpacker):
    table_length = unpacker.int8() + 1
    table = []
    for i in range(table_length):
        # print("-----------------")
        # print(i)
        # print(unpacker.debug())
        byte = unpacker.int8()
        # print(f"byte: {byte}")
        bit_count = unpacker.int8()
        # print(f"bit count: {bit_count}")
        bits = unpacker.get_bits(bit_count)
        # print(f"bits {bits}")
        table.append(TableRow(byte, bits))
        # print("-----------------")
    return table

def consume_next(table, unpacker):
    for row in table:
        if row.bits == unpacker.peek(len(row.bits)):
            unpacker.get_bits(len(row.bits))
            return row.byte


# data = "abbcccc"

# compressed = compress(data)
# print(compressed)

# table = build_table(build_tree(data))
# print(table)

# decompressed = decompress(compressed)
# print(decompressed)

if len(sys.argv) > 1 and sys.argv[1] == "compress":
    for data in sys.stdin:
        compressed = compress(data)
        sys.stdout.write(compressed)
else:
    for data in sys.stdin:
        print(f"data {data}")
        decompressed = decompress(data)
        sys.stdout.write(decompressed)

