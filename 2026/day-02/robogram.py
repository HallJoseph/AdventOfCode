import numpy as np

def part_1(in_data, part=1):
    cur_pos = 0
    dist = 0
    for new_pos in in_data:
        dist += (new_pos - cur_pos)
        if new_pos <= cur_pos:
            dist += 6
        cur_pos = new_pos
        #print(dist, cur_pos)

    print(f"Solution to part {part}: {dist}")


def part_2(in_data):
    # Start by sorting the list
    in_data.sort()
    sorted = np.array(in_data)
    rs = sorted[sorted==0].tolist()
    vs = sorted[sorted==5].tolist()
    bs = sorted[sorted==4].tolist()
    gs = sorted[sorted==3].tolist()
    ys = sorted[sorted==2].tolist()
    os = sorted[sorted==1].tolist()

    # Pass this back to part 1
    part_1(rs + vs + bs + gs + ys + os, 2)


def main(input_path="2026/day-02/input.txt"):
    # Massage the input -- turn string of characters to list numbers
    with open(input_path, "r") as f:
        commands = f.read()

    #commands = "groovyyoyo "
    letter_to_num = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }
    command_list = [letter_to_num[x] for x in commands[:-1]]
    part_1(command_list)
    part_2(command_list)


if __name__ == "__main__":
    main()

