#!/usr/bin/env python3
import sys

samples = []
sequences = []
with open(sys.argv[1]) as vcf:
    for line in vcf:
        if line.startswith("#CHROM"):
            samples = line.rstrip().split("\t")[9:]
            sequences = [[] for _ in samples]
        elif line.strip() and not line.startswith("#"):
            fields = line.rstrip().split("\t")
            if "," in fields[4]:
                raise ValueError("Multiallelic site: " + fields[2])
            gt_index = fields[8].split(":").index("GT")
            codes = []
            for sample_value in fields[9:]:
                gt = sample_value.split(":")[gt_index].replace("|", "/")
                codes.append({"0/0": "0", "1/1": "1"}.get(gt, "?"))
            # For a variable-only matrix used with +ASC, retain both observed states.
            if "0" not in codes or "1" not in codes:
                continue
            for sequence, code in zip(sequences, codes):
                sequence.append(code)

with open(sys.argv[2], "w") as out:
    nsites = len(sequences[0]) if sequences else 0
    out.write(f"{len(samples)} {nsites}\n")
    for sample, sequence in zip(samples, sequences):
        out.write(f"{sample} {''.join(sequence)}\n")
