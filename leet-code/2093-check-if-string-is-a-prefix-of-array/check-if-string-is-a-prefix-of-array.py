class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        s_c = ''

        for word in words:
            s_c += word

            if len(s_c) > len(s):
                return False

            if s_c == s:
                return True

        return False