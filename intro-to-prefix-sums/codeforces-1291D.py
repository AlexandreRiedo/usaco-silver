s = input()
q = int(input())
for _ in range(q):
    l, r = map(int, input().split())

"""
gamegame
memegaga
"""

"""
Hint 1: Simplify the definition

The "k pieces" condition looks scary, but you only need k = 2. 
Show that t is reducible exactly when there's some length 
i with 1 ≤ i < n where the first i characters 
of s and the first i characters of t are anagrams, 
meaning they have equal letter counts.

So "irreducible" means that no proper prefix of t 
has the same letter counts as the prefix of s with the same length.
"""
