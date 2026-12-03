#!/usr/bin/env python
import constants 
import utils

with open("targets.txt") as fp:

    for line in fp:
        target = line.strip()
        h = utils.run_auracle_clone(target)
        print(h)


