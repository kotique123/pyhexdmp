import sys
from . import file_tools
from . import decoder
from . import printing_result


def main():
    input_file = file_tools.open_input_file(sys.argv[1])
    #characters = file_tools.split_to_characters(input_file)
    #input_file.close()
    ints = input_file.read()
    printing_result.print_converted(ints)
if __name__ == "__main__":
    main()