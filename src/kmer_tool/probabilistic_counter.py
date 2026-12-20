#TODO better docs

from .base_counter import base_kmer_counter
from .bloom_filter import bloom_filter

def prob_kmer_counter(text: str, k: int, old_filter, old_count_dict) -> tuple[bloom_filter, dict[str, int]]:
    """Count overlapping, case-sensitive k-mers in uppercase DNA text.
    
    Return only observed k-mers with positive integer counts. Return an empty
    dictionary if k exceeds len(text). The CLI guarantees k >= 1 and A/C/G/T input.
    Reverse complements are counted separately.
    
    Use sketch.
    """

    # run sketching counter

    # 2d hash table
    # For a given item, apply each of the hash functions and put a 1 in every corresponding cell
    # Then for a lookup if you see 1s in every cell the item has possibly been seen
    if old_count_dict:
        counts = old_count_dict.copy()
    else:
        counts = dict()

    if old_filter:
        filter = old_filter.copy()
    else:
        filter = bloom_filter(256, 3)

    # pass 1: all non-unique k-mers (with false positives)
    # for every k-mer in the text, if it's in the bloom filter then add it to the dict if it's not already in the dict, otherwise add it to the bloom filter
    for i in range(len(text) - k + 1):
        pattern = text[i:i+k]

        if filter.inFilter(pattern):
            if pattern not in counts:
                counts[pattern] = 0
        else:
            filter.add(pattern)

    # pass 2: count non-unique kmers
    for j in range(len(text) - k + 1):
        pattern = text[j:j+k]
        if pattern in counts:
            counts[pattern] += 1

    unique_counts = counts.copy()
    for t in counts:
        if counts[t] <= 1:
            unique_counts.pop(t)
    # TODO probably a more efficient way to do this...
    
    return (filter, counts)


    #2pass: see which kmers possibly exist using bloom filter, actually count every possibly seen k-mer

    # run true counter on just possible kmers