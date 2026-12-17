# Word Search Puzzle Generator
import random,string
DIRS=[(0,1),(1,0),(1,1),(1,-1),(0,-1),(-1,0),(-1,-1),(-1,1)]
DIR_NAMES={(0,1):"right",(1,0):"down",(1,1):"down-right",(1,-1):"down-left",
(0,-1):"left",(-1,0):"up",(-1,-1):"up-left",(-1,1):"up-right"}
class WordSearch:
    def __init__(self,size=12,seed=3):
        self.size=size;self.rng=random.Random(seed)
        self.grid=[["."]*size for _ in range(size)];self.key={}
    def place(self,word):
        word=word.upper()
        for _ in range(200):
            dr,dc=self.rng.choice(DIRS);r=self.rng.randrange(self.size);c=self.rng.randrange(self.size)
            cells=[(r+dr*i,c+dc*i) for i in range(len(word))]
            if all(0<=y<self.size and 0<=x<self.size and self.grid[y][x] in (".",word[i]) for i,(y,x) in enumerate(cells)):
                for i,(y,x) in enumerate(cells):self.grid[y][x]=word[i]
                self.key[word]=(r,c,DIR_NAMES[(dr,dc)]);return True
        return False
    def fill(self):
        for r in range(self.size):
            for c in range(self.size):
                if self.grid[r][c]==".":self.grid[r][c]=self.rng.choice(string.ascii_uppercase)
    def render(self):return "\n".join(" ".join(row) for row in self.grid)
if __name__=="__main__":
    ws=WordSearch(12,seed=9)
    for w in ["PYTHON","PUZZLE","CODING","INDIA","ROCKET","GARDEN"]:print(w,"placed:",ws.place(w))
    ws.fill();print(ws.render());print("\nAnswer key:")
    for w,(r,c,d) in ws.key.items():print(f"{w}: row {r+1}, col {c+1}, {d}")
