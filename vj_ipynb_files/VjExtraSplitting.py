import random

def read_xyz_blocks(filename):
    with open(filename, 'r') as f:
       
        lines = [line.strip() for line in f if line.strip() != '']

    blocks = []
    i = 0
    while i < len(lines):
        num_atoms_line = lines[i]

        if not num_atoms_line.isdigit():
            raise ValueError(f"Expected number of atoms on line {i+1}, got: {num_atoms_line}")
        num_atoms = int(num_atoms_line)

        
        if i + num_atoms + 1 >= len(lines):
            raise ValueError(f"Unexpected end of file at block starting line {i+1}")

        block_lines = lines[i : i + num_atoms + 2]
        blocks.append('\n'.join(block_lines) + '\n')  
        i += num_atoms + 2

    return blocks

def split_blocks(blocks, train_ratio=0.8, valid_ratio=0.1):
    random.shuffle(blocks)
    n = len(blocks)
    n_train = int(n * train_ratio)
    n_valid = int(n * valid_ratio)

    train_blocks = blocks[:n_train]
    valid_blocks = blocks[n_train : n_train + n_valid]
    test_blocks = blocks[n_train + n_valid :]

    return train_blocks, valid_blocks, test_blocks

def write_blocks(filename, blocks):
    with open(filename, 'w') as f:
        for block in blocks:
            f.write(block)
            
            if not block.endswith('\n'):
                f.write('\n')

if __name__ == "__main__":
    input_file = 'finalConversionToMace.xyz' 
    train_file = 'train.xyz'
    valid_file = 'valid.xyz'
    test_file = 'test.xyz'

    blocks = read_xyz_blocks(input_file)
    print(f"Total structures found: {len(blocks)}")

    train_blocks, valid_blocks, test_blocks = split_blocks(blocks)
    print(f"Train: {len(train_blocks)}, Validation: {len(valid_blocks)}, Test: {len(test_blocks)}")

    write_blocks(train_file, train_blocks)
    write_blocks(valid_file, valid_blocks)
    write_blocks(test_file, test_blocks)

    print(f" Data split and saved to:\n  {train_file}\n  {valid_file}\n  {test_file}")
