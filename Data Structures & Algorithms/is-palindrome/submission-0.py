class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(char.lower() for char in s if char.isalnum())
        last_letter = len(s) - 1 #Which should be 27 in the example sentence
        for letter in range(len(s)//2):
            if s[letter] != s[last_letter]: # IF letters don't match not palindrome
                return False
            else:
                last_letter -= 1
        return True
                
            

            