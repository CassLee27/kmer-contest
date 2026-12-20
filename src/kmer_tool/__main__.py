"""Standard interface. You will likely need to tweak this to develop your final application"""
import argparse
import json
from pathlib import Path
import gzip

from .counter import count_kmers
from .bloom_filter import bloom_filter
import re


def main():
    parser = argparse.ArgumentParser(description="Count overlapping DNA k-mers")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--k", required=True, type=int)
    args = parser.parse_args()
    if args.k < 1:
        parser.error("k must be positive")

    counts = {} # if you are using direct addressing, you'll want to change this to a list
    filter = None
    # Read fastq
    with gzip.open(args.input, "rt") as handle:
        # Read first line
        header = handle.readline().strip()

        # While there is more data to process
        while header:
            # first line is sequence, which we need
            seq = handle.readline().strip()
            # then skip a plus sign
            handle.readline()
            # then skip the scores
            handle.readline()

            if set(seq) - set("ACGTN"):
                exit("input must contain uppercase A/C/G/T, N, and whitespace only")

            print(f"ID: {header[1:]} | Length: {len(seq)}")

            # process the sequence to remove Ns
            seqs = re.split("N+",seq)

            # update dictionary
                # TODO might be more efficient to pass the old dictionary to the kmer counter and add to that counter as it goes
            for s in seqs:
                filter, counts = count_kmers(s, args.k, filter, counts)
                # new_counts = count_kmers(s, args.k)
                # for k in new_counts:
                #     if k in counts:
                #         counts[k] += new_counts[k]
                #     else:
                #         counts[k] = new_counts[k]

            #counts += count_kmers(seq, args.k)

            # read the next line
            header = handle.readline().strip()

    # further prune so only unique kmers remain 
        # (remove kmers added due to false positive in Bloom filter)
    unique_counts = counts.copy()
    for t in counts:
        if counts[t] <= 1:
            unique_counts.pop(t)
        # TODO probably a more efficient way to do this...
    counts = unique_counts

    # You probably don't want to print them! Think about what we want to do with these counts.
    #print(counts)

    # write counts to file
    if args.output:
        out_name = args.output
    else:
        out_name = "out.txt"
    with open(out_name, "wt") as out_file:
        for k in counts:
            out_file.write(f"{k}: {counts[k]}\n")


if __name__ == "__main__":
    main()
