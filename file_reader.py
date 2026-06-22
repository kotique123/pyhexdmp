class RawBytes:
    def __init__(self, bytes_read : bytes, chunk_count : int):
        self.bytes_from_file = bytes_read
        self.chunk_count = chunk_count
        self.raw_printable_characters = self.find_printable_characters()

    def find_printable_characters(self):
        list_of_printable_characters = []
        for byte in self.bytes_from_file:
            if byte >= 32 and byte <= 126:
                list_of_printable_characters.append(chr(byte))
            else:
                list_of_printable_characters.append('.')
        return list_of_printable_characters

def read_in_chunks(file_path : str, chunk_size=16):
    with open(file_path, 'rb') as file:
        chunk_counter = 0
        while True:
            chunk = file.read(chunk_size) # returns everything up to EOF if chunk_size is greater than file
            if not chunk:
                break
            yield RawBytes(chunk, chunk_counter)
            chunk_counter += 16