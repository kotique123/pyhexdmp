import sys
from . import file_reader
from . import printing_result

def main():
    bytes_from_file = file_reader.read_in_chunks(sys.argv[1])
    
    printable_lines = [printing_result.OutputLine(raw_byte_object) for raw_byte_object in bytes_from_file]
    for line in printable_lines:
        line.print_padded_line()
if __name__ == "__main__":
    main()