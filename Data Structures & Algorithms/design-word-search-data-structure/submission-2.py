class Node:

    def __init__(self):
        self.children = {}
        self.is_word = False


class WordDictionary:

    def __init__(self):
        self.root = Node()
        

    def addWord(self, word: str) -> None:
        curr = self.root
        for letter in word:
            if letter not in curr.children:
                curr.children[letter] = Node()
            curr = curr.children[letter]
        curr.is_word = True
        

    def search(self, word: str) -> bool:
        
        def dfs(index, curr):
            if index == len(word):
                return curr.is_word
            
            letter = word[index]
            if letter == '.':
                for child in curr.children.values():
                    if dfs(index + 1, child):
                        return True
                return False


            if letter not in curr.children:
                return False
            
            return dfs(index + 1, curr.children[letter])

        return dfs(0, self.root)
                
            

