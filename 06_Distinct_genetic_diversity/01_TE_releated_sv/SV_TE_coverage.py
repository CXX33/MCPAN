#!/usr/bin/env python3
import sys


def read_lengths(path):
    lengths = {}
    with open(path) as handle:
        for line in handle:
            if line.strip() and not line.startswith("#"):
                name, length, *_ = line.split()
                lengths[name] = int(length)
    return lengths


def union_length(intervals):
    total = 0
    right = 0
    for start, end in sorted(intervals):
        if start > right:
            total += end - start + 1
        elif end > right:
            total += end - right
        right = max(right, end)
    return total


sv_lengths = read_lengths(sys.argv[1])
te_lengths = read_lengths(sys.argv[2])
hits = {}
with open(sys.argv[3]) as handle:
    for line in handle:
        if not line.strip() or line.startswith("#"):
            continue
        fields = line.split()
        query, subject = fields[:2]
        qstart, qend, sstart, send = map(int, fields[6:10])
        if query not in hits:
            hits[query] = (subject, [], [])
        selected, qintervals, sintervals = hits[query]
        if subject == selected:
            qintervals.append(tuple(sorted((qstart, qend))))
            sintervals.append(tuple(sorted((sstart, send))))

with open(sys.argv[4], "w") as out:
    out.write("Query_id\tqcoverage\tSubject_id\tscoverage\n")
    for query, (subject, qintervals, sintervals) in hits.items():
        qcoverage = union_length(qintervals) / sv_lengths[query]
        scoverage = union_length(sintervals) / te_lengths[subject]
        out.write(f"{query}\t{qcoverage}\t{subject}\t{scoverage}\n")
