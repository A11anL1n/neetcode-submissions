class Solution:
    def isPalindrome(self, s: str) -> bool:
        ls = s.lower() #named ls for lower_s
        new_sentence = []
        for char in ls:
            if char.isalnum():
                new_sentence.append(char)
            else:
                continue
        reversed_s = new_sentence[::-1]
        if reversed_s == new_sentence:
            return True
        return False

        