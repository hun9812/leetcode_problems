class Solution:
    def rotateTheBox(self, boxGrid: list[list[str]]) -> list[list[str]]:
        for i in range(len(boxGrid)):
            nxt = len(boxGrid[0])-1
            for j in range(len(boxGrid[0])-1, -1, -1):
                if boxGrid[i][j] == "*":
                    nxt = j-1
                elif boxGrid[i][j] == "#":
                    if j != nxt:
                        boxGrid[i][nxt] = "#"
                        boxGrid[i][j] = "."
                    nxt -= 1
        
        boxGrid = [list(x[::-1]) for x in zip(*boxGrid)]
        
        return boxGrid