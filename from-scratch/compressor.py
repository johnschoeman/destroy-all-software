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

def lookup_bits(table, bits):
    for row in table:
        if row.bits == bits:
            return row.byte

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

    for _, byte in enumerate(bytes):
        bits = lookup_byte(table, byte)
        packer.add_bits(bits)

    packer.debug()

    return packer.pack()


def decompress(table, data):
    unpacker = BinUnpacker(data)
    data_length = unpacker.int32()

    print(data_length)

    if data:
        [next_byte, next_data] = consume_next(table, data)
        return chr(next_byte) + decompress(table, next_data)
    else:
        return ""

def consume_next(table, data):
    for i in range(len(data)):
        bits = data[0:(i+1)]
        maybe_byte = lookup_bits(table, bits)
        # print(maybe_byte, bits)
        if maybe_byte:
            return [maybe_byte, data[(i+1):]]

data = "abbcccc"

compressed = compress(data)
print(compressed)

table = build_table(build_tree(data))
print(table)

decompressed = decompress(table, compressed)
print(decompressed)
