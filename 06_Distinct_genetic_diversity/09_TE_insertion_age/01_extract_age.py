#!/usr/bin/env python3
import sys

with open(sys.argv[1]) as source, open(sys.argv[2], "w") as out:
    header = source.readline().split()
    columns = ("MarkerID", "Clock", "Filtered", "N_Concordant", "N_Discordant",
               "PostMean", "PostMode", "PostMedian")
    indices = {name: header.index(name) for name in columns}
    out.write("\t".join(columns) + "\n")
    for line in source:
        if not line.strip():
            continue
        fields = line.split()
        if fields[indices["Clock"]] == "J" and fields[indices["Filtered"]] == "1":
            out.write("\t".join(fields[indices[name]] for name in columns) + "\n")
