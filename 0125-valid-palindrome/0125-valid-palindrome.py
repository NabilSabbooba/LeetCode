class Solution:
    def isPalindrome(self, s: str) -> bool:
 
        clean_text = ""

        for char in s:
            if char.isalnum():
                clean_text += char

        s=clean_text.lower()




        for i in range(len(s)//2):
            if s[i] != s[-i -1]:
                return False
                

        return True


