# NOTE: may have to install mmh3 using command "pip install mmh3" to get hashing to work
import mmh3
import random

class bloom_filter:
    """
    Bloom filter
    """

    # m is size of alphabet
    # n is number of hash functions
    def __init__(self, m,n):
        self.n = n
        self.m = m
        self.filter :list[int]= [0]*n
            # list of n  m bit  sequences (represented as ints)
            # each of n hash function maps to m bit int
        # generate n random seeds for hash functions from 0 to 2^32
        self.seeds = random.sample(range(2**32), n)

    def add(self, val):
        """
        Add given value to Bloom filter.
        """
        # don't hash an empty str
        if len(val) == 0:
            return
        # for every hash function, hash the value and set spot in filter to true
            # using % to constrain digest to m values
        for i in range(self.n):
            self.filter[i] = self.filter[i] | (1 << (mmh3.hash(val, self.seeds[i], signed=False) % self.m))


    def inFilter(self, val):
        """
        Look up given value in Bloom filter.
        """
        # check that the spot for each hash is true
        for i in range(self.n):
            if not self.filter[i] & (1 << (mmh3.hash(val, self.seeds[i], signed=False) % self.m)):
                return False
        return True
