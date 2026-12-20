# may have to install mmh3 using command "pip install mmh3" to get hashing to work
import mmh3
import random

class bloom_filter:
    # m is size of alphabet
    # n is number of hash functions
    #TODO could make seeds a param that can be passed as well
    def __init__(self, m,n):
        self.n = n
        self.m = m #TODO i think that m is actually set by the murmur hash allowable length which i think is 32b
        self.filter :list[int]= [0]*n
            # list of 32b bit sequences (represented as ints)
            # each hash function maps to 32b int, 
        # generate n random hash functions using random seeds from 0 to 2^32
        self.seeds = random.sample(range(2**32), n)
            #TODO uncomment the randomness
        #print(f"seeds: {self.seeds}")


    # biggest value that it can hash to is 2^32-1 --> need a 2^32 b bitstring
    # that takes 

    # 2^2-1 = 3
    # 0 1 2 4 8
    # 0 1 2 3



    # # hash a value to get its indices in the filter
    # def hash(self, val):
    #     indices = []*self.n
    #     for i in range(self.n):
    #         indices[i] = mmh3.hash(val, self.seeds[i])
    #     return indices

    def copy(self):
        new = bloom_filter(self.m, self.n)
        new.filter = self.filter.copy()
        new.seeds = self.seeds.copy()
        return new

    # add a value to the bloom filter
    def add(self, val :str):
        # don't hash an empty str
        if len(val) == 0:
            return
        # for every hash function, hash the value and set spot in filter to true
            # using % to constrain digest to m values
        for i in range(self.n):
            #print(f"hash {i}: {mmh3.hash(val, self.seeds[i], signed=False)}")
            #print(f"hash smaller {i}: {mmh3.hash(val, self.seeds[i], signed=False) % self.m}")
            #print(mmh3.hash(val))
            #self.filter[i] = self.filter[i] | (1 << (1 % self.m))
            self.filter[i] = self.filter[i] | (1 << (mmh3.hash(val, self.seeds[i], signed=False) % self.m))
        #print(f"filter: {self.filter}")


    # look up a value in the bloom filter
    def inFilter(self, val):
        # check that the spot for each hash is true
        for i in range(self.n):
            #if not self.filter[i] & (1 << (1 % self.m)):
            if not self.filter[i] & (1 << (mmh3.hash(val, self.seeds[i], signed=False) % self.m)):
                #print("not in")
                return False
        #print("in")
        return True

# def bin(s):
#     return str(s) if s<=1 else bin(s>>1) + str(s&1)

#f = bloom_filter(256, 3)
# start with m as 256 (list of 256b ints can represent bloom filter)
# each digest is 8b max
        #TODO better hash

#f.add("A")
#f.inFilter("A")
#f.inFilter("B")


#print(bin(265845599156983174580761412056068915))

