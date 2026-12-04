def count_kmers(text: str, k: int) -> dict[str, int]:
    """Count overlapping, case-sensitive k-mers in uppercase DNA text.

    Return only observed k-mers with positive integer counts. Return an empty
    dictionary if k exceeds len(text). The CLI guarantees k >= 1 and A/C/G/T input.
    Reverse complements are counted separately.
    """
    freqDic = {}

    # for every k-mer in the text, add to its count in the dictionary
    for i in range(len(text) - k + 1):
        pattern = text[i:i+k]

        try:
            freqDic[pattern] += 1
        except KeyError:
            freqDic[pattern] = 1

        # if pattern not in freqDic:
        #     freqDic[pattern] = 1
        # else:
        #     freqDic[pattern] += 1
    
    return freqDic
