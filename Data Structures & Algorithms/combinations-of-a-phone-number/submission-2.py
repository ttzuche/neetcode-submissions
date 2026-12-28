class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        mapping = {
            '2' : 'abc',
            '3' : 'def',
            '4' : 'ghi',
            '5' : 'jkl',
            '6' : 'mno',
            '7' : 'pqrs',
            '8' : 'tuv',
            '9' : 'wxyz'}

        if not digits:
            return []
        result = []
        permutation = []

        def dfs(index):
            if index == len(digits):
                result.append("".join(permutation))
                return

            letters = mapping[digits[index]]
            for letter in letters:
                permutation.append(letter)
                dfs(index + 1)
                permutation.pop()
            
        dfs(0)
        return result