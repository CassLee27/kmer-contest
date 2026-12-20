#TODO better docs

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
        counts = old_count_dict
    else:
        counts = dict()

    if old_filter:
        filter = old_filter
    else:
        filter = bloom_filter(120000, 3)
        #filter = bloom_filter(29121748, 3)
        # following, 
        # bloom filter has 4x as many bits as expected num kmers
            # based on the vibrio genome, ~18.3% of 9mers appear in genome
            # there are l-k+1 kmers in a length l genome so because k is so much smaller than l we can approximate that as l
                # each read is 200bp on average
                # l * 0.18 = 22,574,041,892 * 200bp * 0.18 = 812,665,508,000 for the whole genome
                # but the longest number of reads we use is 10,000,000 --> 1,800,000 --> 360,000,000
                # the shortest number of reads is 1,000 --> 180 --> 36,000
                # while it would be much better to have the count of bps for the actual file or estimate it from the file size for each benchmark, that's currently too much work so that's an extension and I'm going to just choose a middle value lol
            # and using 3 hash functions based on Melsted and Pritchard (2011)
                # num h fx should be around (size of bloom filter)/(num kmers) * ln2
            # so actually alphabets are multiples of 12 not 36
            # this hash function is also noticeably slower with a larger alphabet (which really should probably not be the case)
            # so I chose an intermediate size


        # DELETE --
            # start with m as 256 (list of 256b ints can represent bloom filter)
            # each digest is 8b max
            # so each hash function's alphabet should have around 87,365,244/3 = 29,121,748 characters

        # m = 4n
        # d = 4n/n ln 2

        # d = 3


    # pass 1: all non-unique k-mers (with false positives)
    # for every k-mer in the text, if it's in the bloom filter then add it to the dict if it's not already in the dict, otherwise add it to the bloom filter
    for i in range(len(text) - k + 1):
        pattern = text[i:i+k]
        # print(f"pattern: {pattern}")

        if filter.inFilter(pattern):
            if pattern not in counts:
                counts[pattern] = 0
        else:
            filter.add(pattern)

    # print(f"counts: {counts}")

    # pass 2: count non-unique kmers
    for j in range(len(text) - k + 1):
        pattern = text[j:j+k]
        if pattern in counts:
            counts[pattern] += 1

    # print(f"counts: {counts}")

    # # TODO comment this out when running overall bc this is in __main__
    # unique_counts = counts.copy()
    # for t in counts:
    #     if counts[t] <= 1:
    #         unique_counts.pop(t)
    # return filter, unique_counts
    # #TODO probably a more efficient way to do this...
    
    return (filter, counts)


    #2pass: see which kmers possibly exist using bloom filter, actually count every possibly seen k-mer

    # run true counter on just possible kmers