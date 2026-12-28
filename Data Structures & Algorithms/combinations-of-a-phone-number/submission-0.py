class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
            
        res = []
        d = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }
        char_seen = set()
        digit_seen = set()

        def dfs(combination, idx):
            if len(digits) == idx:
                res.append(combination)
                return
            
            for char in d[digits[idx]]:
                combination += char
                dfs(combination, idx + 1)
                combination = combination[:-1]

        dfs("", 0)
        return res