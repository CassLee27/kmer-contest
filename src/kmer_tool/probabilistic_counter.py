from .bloom_filter import bloom_filter

def prob_kmer_counter(text: str, k: int, old_filter, old_count_dict) -> tuple[bloom_filter, dict[str, int]]:
    """Count overlapping, case-sensitive, non-unique k-mers in uppercase DNA text.
    
    Return only observed k-mers with integer counts >= 1. Return an empty
    dictionary if k exceeds len(text). The CLI guarantees k >= 1 and A/C/G/T input.
    Reverse complements are counted separately.
    
    Uses Bloom filter to identify possible non-unique k-mers. Then counts the candidate non-unique k-mers.

    Return Bloom filter and final count dictionary.
    """

    # set up k-mer count dictionary and Bloom filter
    # if a Bloom filter or count dictionary were passed in, add new k-mers into these structures
    if old_count_dict:
        counts = old_count_dict
    else:
        counts = dict()

    if old_filter:
        filter = old_filter
    else:
        filter = bloom_filter(60000, 3)
        # following "Efficient counting of k-mers in DNA sequences using a bloom filter," Melsted and Pritchard 2011
            # number of hash fx should be around (size of bloom filter)/(num non-unique kmers) * ln2
            # 3 hash functions, size of bloom filter is 4 * num non-unique kmers
        # and Vibrio cholera genome, ~18.3% of 9mers appear in genome
        # then tuned based on benchmarking results

    # pass 1: identify all non-unique k-mers (with false positives)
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

    # NOTE: uncomment this when not running this counter via __main__
    # # remove false positives from final count dictionary
    # unique_counts = counts.copy()
    # for t in counts:
    #     if counts[t] <= 1:
    #         unique_counts.pop(t)
    # counts = unique_counts
    
    return (filter, counts)