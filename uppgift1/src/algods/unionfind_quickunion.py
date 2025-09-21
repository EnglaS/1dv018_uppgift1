# Uppgift 2
from typing import List  # noqa: UP035


class UnionFind:
    def __init__(self, n: int):
        if n < 0:
            raise ValueError("n must be positive")
        self.parent: List[int] = list(range(n)) # parent[i] = förälder eller i själv om rot  # noqa: E501, UP006
        self.size: List[int] = [1] * n # size[i] = storlek på trädet med roten i  # noqa: UP006
        self.count: int = n # antal komponenter

    def _root(self, p: int) -> int:
        """Hitta rot, med path compression (path halving)."""
        while p != self.parent[p]:
            # komprimera genom att hoppa upp två steg i taget
            self.parent[p] = self.parent[self.parent[p]]
            p = self.parent[p]
        return p

    def connected(self, p: int, q: int) -> bool:
        return self._root(p) == self._root(q)

    def union(self, p: int, q: int) -> None:
        """Förena komponenterna via deras rötter; 
        vikta så det minsta trädet hängs under det största."""
        rootP, rootQ = self._root(p), self._root(q)
        if rootP == rootQ:
            return
        if self.size[rootP] < self.size[rootQ]:
            self.parent[rootP] = rootQ
            self.size[rootQ] += self.size[rootP]
        else:
            self.parent[rootQ] = rootP
            self.size[rootP] += self.size[rootQ]
        self.count -= 1

    def __str__(self) -> str:
        groups: dict[int, list[int]] = {}
        for i in range(len(self.parent)):
            r = self._root(i)
            groups.setdefault(r, []).append(i)
        return " ".join("{" + ",".join(map(str, g)) + "}" for g in groups.values())
