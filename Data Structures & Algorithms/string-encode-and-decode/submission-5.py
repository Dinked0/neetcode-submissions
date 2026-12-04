import random

class Solution:

    def __init__(self):
        self.d = {}
        self.rev = {}

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""

        for s in strs:
            if s not in self.d:
                code = random.randint(1, 256)
                while code in self.rev:
                    code = random.randint(1, 256)

                self.d[s] = code
                self.rev[code] = s

            encoded_str += str(self.d[s]) + " "

        return encoded_str

    def decode(self, s: str) -> List[str]:
        ans = []
        check = s.split()

        for st in check:
            ans.append(self.rev[int(st)])

        return ans