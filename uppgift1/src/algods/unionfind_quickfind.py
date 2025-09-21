# Uppgift 1:
# Implementera den första varianten av UnionFind (quick find).

from typing import List  # noqa: UP035


class QuickFindUF:
    def __init__(self, n: int):
        if n < 0:
            raise ValueError("n must be positive")
        # id[i] is the component identifier for i
        self.id: List[int] = list(range(n))  # noqa: UP006

    def find(self, p: int) -> int:
        """Returns the component identifier for p"""
        return self.id[p]

    def connected(self, p: int, q: int) -> bool:
        """Returns True if p and q are in the same component"""
        return self.find(p) == self.find(q)

    def union(self, p: int, q: int) -> None:
        """Merge components containing p and q"""
        pid, qid = self.find(p), self.find(q)
        if pid == qid:
            return
        # change all entries with id[i] = pid to qid
        for i, v in enumerate(self.id):
            if v == pid:
                self.id[i] = qid

    # Nicely print the array
    def __str__(self) -> str:
        groups: dict[int, list[int]] = {}
        for i, gid in enumerate(self.id):
            groups.setdefault(gid, []).append(i)
        return " ".join("{" + ",".join(map(str, g)) + "}" for g in groups.values())