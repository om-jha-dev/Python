# Simple Huffman Encoding Example
from collections import Counter, heapq

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

def huffman_encoding(s):
    heap = [[freq, Node(char, freq)] for char, freq in Counter(s).items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)[1]
        right = heapq.heappop(heap)[1]
        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(heap, [merged.freq, merged])

    root = heap[0][1]
    codes = {}
    def encode(node, code=""):
        if node.char:
            codes[node.char] = code
            return
        encode(node.left, code + "0")
        encode(node.right, code + "1")
    encode(root)
    return codes

# Example
text = "hacktoberfest"
codes = huffman_encoding(text)
print("Character Codes:", codes)
