import random

class Solution:

    def __init__(self):
        self.d = {}

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        used = set()

        for s in strs:
            if s not in self.d:
                code = random.randint(1, 256)
                while code in used or code in self.d.values():
                    code = random.randint(1, 256)
                self.d[s] = code

            encoded_str += str(self.d[s])
            encoded_str += " "

        return encoded_str

    def decode(self, s: str) -> List[str]:
        ans = []
        check = s.split()

        for st in check:
            decoded_str = ""
            for strs, code in self.d.items():
                if int(st) == code:
                    decoded_str += strs
            ans.append(decoded_str)

        return ans