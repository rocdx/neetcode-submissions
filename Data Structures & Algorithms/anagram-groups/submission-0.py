class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # make a hashmap of each word and the letter counts in them
        # anytime a new combination comes up thats a new bucket

        groups = {}

        for word in strs:
            count = 26 * [0]
            for char in word:
                count[ord(char) - ord("a")] += 1
            
            key = tuple(count)

        
            #create an empty list if the code has not been seen yet
            if key not in groups:
                groups[key] = []
        
            # add every word to its group
            groups[key].append(word)
        
        return list(groups.values())
        

