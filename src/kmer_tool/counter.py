from .base_counter import base_kmer_counter
from .probabilistic_counter import prob_kmer_counter
from .bloom_filter import bloom_filter

def count_kmers(text: str, k: int, filter=None, count_dict=None) -> tuple[bloom_filter,dict[str,int]]:
    """Count overlapping, case-sensitive, non-unique k-mers in uppercase DNA text.
    Uses Bloom filter for first pass of probabilistic counting then second pass of real counting.

    Return only observed k-mers with positive integer counts. Return an empty
    dictionary if k exceeds len(text). The CLI guarantees k >= 1 and A/C/G/T input.
    Reverse complements are counted separately.
    """

    # return base_kmer_counter(text, k) # counts all k-mers, including unique k-mers

    # c = base_kmer_counter(text, k)
    # unique_counts = dict()

    # for key in c:
    #     if c[key] == 1:
    #         unique_counts[key] = 1

    # print(unique_counts)
    # print(f"len: {len(unique_counts)}")

    #return c


    return prob_kmer_counter(text,k,filter,count_dict)
