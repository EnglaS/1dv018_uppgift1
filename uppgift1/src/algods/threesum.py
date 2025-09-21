# Uppgift 4 och 5
from typing import List, Tuple  # noqa: UP035


def threesum_bruteforce(nums: List[int]) -> List[List[int]]:  # noqa: UP006
    """
    O(N^3) brute force:
    - Loopar över alla tripplar i<j<k
    - Kollar om summan är 0
    - Deduplicerar genom att lägga sorterade tripplar i en set
    Returnerar en lista av tripplar (varje tripplad lista är stigande).
    """
    n = len(nums)
    res: set[Tuple[int, int, int]] = set()  # noqa: UP006

    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] + nums[j] + nums[k] == 0:
                    trip = tuple(sorted((nums[i], nums[j], nums[k])))
                    res.add(trip)

    return [list(t) for t in sorted(res)]

def threesum_two_pointers(nums: List[int]) -> List[List[int]]:  # noqa: UP006
    """
    O(N^2): sortera + två pekare.
    - Fixera nums[i]; använd två pekare l/r för att hitta par som summerar till -nums[i].
    - Hoppa över dubbletter så resultatet blir unikt.
    Returnerar tripplar i stigande ordning per trippel och utan duplicat.
    """
    nums = sorted(nums)
    n = len(nums)
    res: List[List[int]] = []  # noqa: UP006

    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue              # hoppa dubblett på i
        if nums[i] > 0:
            break                 # resten är positiva → ingen summa 0

        l, r = i + 1, n - 1  # noqa: E741
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if s == 0:
                res.append([nums[i], nums[l], nums[r]])
                l += 1; r -= 1
                # hoppa dubbletter på l och r
                while l < r and nums[l] == nums[l - 1]:
                    l += 1
                while l < r and nums[r] == nums[r + 1]:
                    r -= 1
            elif s < 0:
                l += 1
            else:
                r -= 1
    return res