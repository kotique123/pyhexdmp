from . import decoder

class Line:
    def __init__(self, increment : int):
        self.line_number = increment * 16
        self.hex_pairs = []
        self.printable = []

    def make_pairs(self, items : []):
        pair = []
        if len(items) % 2 != 0:
            pair.append(decoder.to_hex(items[:-1]))
            self.hex_pairs.append(tuple(pair))
    
        for item in items:
            pair.append(decoder.to_hex(item))
            if len(pair) == 2:
                self.hex_pairs.append(tuple(pair))
                pair = []

    def get_printable(self, items: []):
        for item in items:
            self.printable.append(chr(item))
    
    def build_a_line(self):
        return "{:08X}: {hex_pairs} {printable}".format(self.line_number, hex_pairs=self.hex_pairs, printable=self.printable)
    
def print_a_tuple(input_tuple : tuple):
    return "".join(input_tuple)

def print_converted(input_list: []):
    buffer = []
    item_counter = 0
    line_counter = 0
    for item in input_list:
        buffer.append(item)
        item_counter += 1
        if item_counter == 16:
            line = Line(line_counter)
            line.make_pairs(buffer)
            line.get_printable(buffer)
            print(line.build_a_line())
            buffer = []
            item_counter = 0
            line_counter += 1