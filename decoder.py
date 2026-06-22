from . import file_reader

class HexCharacters:
    def __init__(self, RawByteObject : file_reader.RawBytes):
        self.list_of_hexes = RawByteObject.bytes_from_file
        self.chunk_count = RawByteObject.chunk_count

def bytes_to_hex(raw_byte):
    return hex(raw_byte)