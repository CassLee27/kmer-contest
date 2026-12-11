#TODO better docs

from .base_counter import base_kmer_counter

def prob_kmer_counter(text: str, k: int) -> dict[str, int]:
    """Count overlapping, case-sensitive k-mers in uppercase DNA text.
    
    Return only observed k-mers with positive integer counts. Return an empty
    dictionary if k exceeds len(text). The CLI guarantees k >= 1 and A/C/G/T input.
    Reverse complements are counted separately.
    
    Use sketch.
    """

    # run sketching counter

    # run true counter on just possible kmers


    return None