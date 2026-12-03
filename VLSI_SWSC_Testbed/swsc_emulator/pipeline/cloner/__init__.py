import utils

with open("targets.txt") as fp:

    for line in fp:
        target = line.strip()
        h = utils.run_clone(target)
        print(h)


