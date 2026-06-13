def open_input_file(path : str):
    return open(path, "rb")

def split_into_bytes(input_file):
    stringified_file = input_file.read()
    return list(stringified_file)
