# AoC Day 1

import pandas as pd

def solver(input: pd.DataFrame, part=1):
    print(input)
    grouped = input.groupby("number")
    if part == 1:
        top3 = grouped.sum().sort_values(by='tally', ascending=False).head(3).index
    else:
        top3 = grouped.sum().sort_values(by='tally', ascending=True).head(3).index
    res = 1
    for x in top3.values:
        res *= x
    print(f"Part {part} solution: {res}")


def main(input_path="2026/day-01/input.txt"):
    input_df = pd.read_csv(input_path, names=["number"])
    input_df["tally"] = 1
    solver(input_df)
    solver(input_df, 2)


if __name__ == "__main__":
    main()
