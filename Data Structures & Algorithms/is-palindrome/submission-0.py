import string 

class Solution:
    def isPalindrome(self, s: str) -> bool:

        s = s.translate(str.maketrans('', '', string.punctuation))
        s = s.translate(str.maketrans('', '', string.whitespace))
        return s.strip().lower() == s[::-1].strip().lower()

