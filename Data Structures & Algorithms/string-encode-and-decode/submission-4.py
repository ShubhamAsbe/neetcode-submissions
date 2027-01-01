class Solution:

    def encode(self, strs: List[str]) -> str:
        s=""
        for word in strs:
            s+=str(len(word))+"#"
            s+=word
        return s

    def decode(self, s: str) -> List[str]:
        ans = []
        num = ""
        i = 0
        while i < len(s):
            if s[i] == "#":
                length = int(num)
                start = i + 1
                end = start + length
                ans.append(s[start:end])
                num = ""
                i = end          # jump over the whole word
            else:
                num += s[i]      # still reading the label
                i += 1
        return ans        