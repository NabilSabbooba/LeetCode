class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        words = {}

        for i in strs:
            sortedWord = "".join(sorted(i))
            if sortedWord not in words:
                words[sortedWord] = []
            words[sortedWord].append(i)
        
        return words.values()
        
            