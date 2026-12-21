from .base_counter import base_kmer_counter
from .probabilistic_counter import prob_kmer_counter
from .bloom_filter import bloom_filter

def count_kmers(text: str, k: int, filter=None, count_dict=None) -> tuple[bloom_filter,dict[str,int]]:
    """Count overlapping, case-sensitive, non-unique k-mers in uppercase DNA text.

    Return only observed k-mers with positive integer counts. Return an empty
    dictionary if k exceeds len(text). The CLI guarantees k >= 1 and A/C/G/T input.
    Reverse complements are counted separately.
    """

    # uses probabilistic Bloom filter-based algorithm
    return prob_kmer_counter(text,k,filter,count_dict)
