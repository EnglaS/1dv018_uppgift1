from algods.unionfind_quickunion import UnionFind


def test_weighted_basic():
    uf = UnionFind(10)
    uf.union(1, 2)
    uf.union(2, 3)
    uf.union(4, 5)
    assert uf.connected(1, 3)
    assert not uf.connected(1, 4)
    uf.union(3, 4)
    assert uf.connected(1, 5)
    assert uf.count == 6  # 10 start, 4 unika unions => 6 komponenter