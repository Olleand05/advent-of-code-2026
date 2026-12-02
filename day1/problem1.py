dict = {}

with open("input.txt") as f:
    for line in f:
        id = int(line.strip())
        if id in dict:
            dict[id] += 1
        else:
            dict[id] = 1


def main():
    top_three = []
    top_three.append(max(dict, key=dict.get))
    dict.pop(max(dict, key=dict.get))
    top_three.append(max(dict, key=dict.get))
    dict.pop(max(dict, key=dict.get))
    top_three.append(max(dict, key=dict.get))
    dict.pop(max(dict, key=dict.get))
    final_id = top_three[0] * top_three[1] * top_three[2]
    print(final_id)


if __name__ == "__main__":
    main()
