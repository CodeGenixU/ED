class Bi_map:
    def __init__(self, pair: list):
        self.forward_set = set()
        self.backward_set = set()
        self.forward = {}
        self.backward = {}
        for i in pair:
            f,b = i
            self.forward[f] = b
            self.backward[b] = f
            self.forward_set.add(f)
            self.backward_set.add(b)
    
    def get(self, element):
        if element in self.forward_set:
            return self.forward[element]
        elif element in self.backward_set:
            return self.backward[element]
        else :
            return element

base16 = Bi_map([(10,"A"),(11,"B"),(12,"C"),(13,"D"),(14,"E"),(15,"F")])
octal_bin = [
    (0, "000"),
    (1, "001"),
    (2, "010"),
    (3, "011"),
    (4, "100"),
    (5, "101"),
    (6, "110"),
    (7, "111")
]
hexa_bin = [
    ("0", "0000"),
    ("1", "0001"),
    ("2", "0010"),
    ("3", "0011"),
    ("4", "0100"),
    ("5", "0101"),
    ("6", "0110"),
    ("7", "0111"),
    ("8", "1000"),
    ("9", "1001"),
    ("A", "1010"),
    ("B", "1011"),
    ("C", "1100"),
    ("D", "1101"),
    ("E", "1110"),
    ("F", "1111")
]

octa_bin = Bi_map(octal_bin)
hex_bin = Bi_map(hexa_bin)

base64_pairs = [
    (0, 'A'), (1, 'B'), (2, 'C'), (3, 'D'), (4, 'E'), (5, 'F'), (6, 'G'), (7, 'H'),
    (8, 'I'), (9, 'J'), (10, 'K'), (11, 'L'), (12, 'M'), (13, 'N'), (14, 'O'), (15, 'P'),
    (16, 'Q'), (17, 'R'), (18, 'S'), (19, 'T'), (20, 'U'), (21, 'V'), (22, 'W'), (23, 'X'),
    (24, 'Y'), (25, 'Z'), (26, 'a'), (27, 'b'), (28, 'c'), (29, 'd'), (30, 'e'), (31, 'f'),
    (32, 'g'), (33, 'h'), (34, 'i'), (35, 'j'), (36, 'k'), (37, 'l'), (38, 'm'), (39, 'n'),
    (40, 'o'), (41, 'p'), (42, 'q'), (43, 'r'), (44, 's'), (45, 't'), (46, 'u'), (47, 'v'),
    (48, 'w'), (49, 'x'), (50, 'y'), (51, 'z'), (52, '0'), (53, '1'), (54, '2'), (55, '3'),
    (56, '4'), (57, '5'), (58, '6'), (59, '7'), (60, '8'), (61, '9'), (62, '+'), (63, '/')
]

base64 = Bi_map(base64_pairs)

def converter(n: int, b: int, custom_base = None) -> str:
    converted = ""
    if n == 0:
        return "0"
    while n != 0:
        remainder = n % b
        n = (n - remainder) // b
        if custom_base != None:
            remainder = custom_base.get(remainder)
        converted += str(remainder)
    return converted[::-1]

def reverser(n: str, b: int, custom_base = None) -> int:
    number = 0
    for i in n:
        if custom_base != None:
            remainder = custom_base.get(i)
        else:
            remainder = i
        number = (number * b) + int(remainder)
    return number

def base_converter(to_convert: str, fb: int = 10,  custom_base_f = None, tb: int = 10, custom_base_b = None) -> str:
    if fb != 10:
        converted = reverser(to_convert, fb, custom_base_f)
    else :
        converted = to_convert
    if tb != 10:
        convert = converter(converted, tb, custom_base_b)
    else :
        convert = converted

    return convert

def binary_to_oct_or_hex(bin: str, b: int) -> str:
    n = 3 if b == 8 else 4
    pad = (n - (len(bin) % n)) % n
    binary = "0"*pad + bin
    encode = ""
    for i in range(0,len(binary),n):
        middle = binary[i:i+n]
        encode += str(octa_bin.get(middle)) if b == 8 else (hex_bin.get(middle))
    return encode

def oct_or_hex_to_binary(encoded: str, b : int) -> str:
    decode = ""
    for i in encoded:
        decode += octa_bin.get(i) if b == 8 else hex_bin.get(i)
    return str(int(decode))

def encoding(char: str):
    return str(ord(char))

def decoding(code: int):
    return chr(code)
def encoder(message: str) -> str:
    encode = ""
    PIN = "1"
    for i in message:
        code = encoding(i)
        PIN += "0" if len(code) == 2 else "1"
        encode += code
    transform_to_oct = converter(int(encode),8)
    transform_to_hex = converter(int(transform_to_oct),16,base16)
    Short_PIN = reverser(PIN,2)
    final = transform_to_hex + "!" + str(Short_PIN)

    return final

def decoder(Message: str, PIN: int) -> str:
    transform_to_oct = reverser(Message,16,base16)
    transform_to_original = str(reverser(str(transform_to_oct),8))
    Expanded_PIN = converter(PIN,2)
    Original_message = ""
    start = stop = 0
    for i in Expanded_PIN[1:]:
        length = 2 if i == "0" else 3
        stop += length 
        code = transform_to_original[start:stop]
        Original_message += decoding(int(code))
        start = stop
    return Original_message

#Trial