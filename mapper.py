#!/usr/bin/env python
import sys
import csv

reader = csv.reader(sys.stdin, delimiter='\t')

for row in reader:
    if len(row) < 15:
        continue
    if row[1].strip() == "OP_CARRIER":
        continue

    carrier = row[1].strip()
    dep_delay = row[7].strip()
    arr_delay = row[14].strip()

    if carrier and dep_delay and arr_delay:
        try:
            dep_delay = float(dep_delay)
            arr_delay = float(arr_delay)
            print("%s\t%s\t%s" % (carrier, dep_delay, arr_delay))
        except ValueError:
            continue
