from algods.threesum import threesum_bruteforce, threesum_two_pointers


def norm(sol):  # hjälp för jämförelse
    return sorted(sorted(t) for t in sol)

def test_example():
    nums = [-1, 0, 1, 2, -1, -4]
    expected = [[-1, -1, 2], [-1, 0, 1]]
    assert norm(threesum_bruteforce(nums)) == norm(expected)

def test_no_solution():
    assert threesum_bruteforce([1,2,3]) == []

def test_all_zeroes():
    assert threesum_bruteforce([0,0,0,0]) == [[0,0,0]]

def test_match_bruteforce_on_sample():
    nums = [-1, 0, 1, 2, -1, -4]
    assert norm(threesum_two_pointers(nums)) == norm([[-1,-1,2], [-1,0,1]])

def test_all_zeroes_two_ptr():
    assert threesum_two_pointers([0,0,0,0]) == [[0,0,0]]

def test_two_ptr_matches_bruteforce_small_random():
    import random
    random.seed(0)
    for _ in range(10):
        arr = [random.randint(-5,5) for _ in range(20)]
        assert norm(threesum_two_pointers(arr)) == norm(threesum_bruteforce(arr))