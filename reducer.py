#!/usr/bin/env python
import sys

current_carrier = None
total_dep_delay = 0.0
total_arr_delay = 0.0
count = 0

for line in sys.stdin:
    line = line.strip()
    data = line.split("\t")

    if len(data) == 3:
        carrier = data[0]


        try:
            dep_delay = float(data[1])
            arr_delay = float(data[2])
        except ValueError:
            continue

        if current_carrier == carrier:
            total_dep_delay += dep_delay
            total_arr_delay += arr_delay
            count += 1
        else:
            if current_carrier is not None:
                print("%s\t%.2f\t%.2f\t%.2f\t%.2f" %
                      (current_carrier, total_dep_delay,
                       total_dep_delay / count,
                       total_arr_delay,
                       total_arr_delay / count))

            current_carrier = carrier
            total_dep_delay = dep_delay
            total_arr_delay = arr_delay
            count = 1



if current_carrier is not None:
    print("%s\t%.2f\t%.2f\t%.2f\t%.2f" %
          (current_carrier, total_dep_delay,
           total_dep_delay / count,
           total_arr_delay,
           total_arr_delay / count))
