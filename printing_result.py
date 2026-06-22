from . import file_reader

class OutputLine:
    def __init__(self, raw_byte_object: file_reader.RawBytes):
        bytes_list = [f'{raw_byte:X}' for raw_byte in raw_byte_object.bytes_from_file]
        iterator = iter(bytes_list)
        groups_of_hexes = list(zip(iterator, iterator))
        self.result_hexes = ' '.join([''.join(tuple_of_hexes) for tuple_of_hexes in groups_of_hexes])
        self.printable_characters = "".join(raw_byte_object.raw_printable_characters)
        self.line_number = raw_byte_object.chunk_count
    def print_padded_line(self):
        print(f'{self.line_number:08X}: {self.result_hexes} :{self.printable_characters}')