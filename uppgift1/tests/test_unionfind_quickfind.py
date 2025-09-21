from algods.unionfind_quickfind import QuickFindUF


def test_basic():
    uf = QuickFindUF(8)
    uf.union(0, 1)
    uf.union(6, 7)
    assert uf.connected(0, 1)
    assert uf.connected(6, 7)
    assert not uf.connected(0, 6)
    uf.union(1, 2)
    assert uf.connected(0, 2)