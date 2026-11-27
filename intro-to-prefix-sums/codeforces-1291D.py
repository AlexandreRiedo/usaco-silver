s = input()
q = int(input())
init = [0] * 26
states = [tuple(init)]

for char in s:
    char_id = ord(char) - 97
    states.append(
        tuple(x if id != char_id else x + 1 for id, x in enumerate(states[-1]))
    )


for _ in range(q):
    l, r = (int(x) - 1 for x in input().split())
    if (
        l == r
        or s[l] != s[r]
        or (sum(bool(cr - cl) for cr, cl in zip(states[r + 1], states[l])) >= 3)
    ):
        print("Yes")
    else:
        print("No")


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


Hint 2: Easy cases

Length 1: always Yes, since you can't split it.
Only one distinct letter and length ≥ 2 (like "aaa"): 
No, because the only anagram is the string itself.

Now play with small two-letter strings by hand: 
"ab", "aba", "abb", "abba", "baab". 
Watch what the first and last characters of each substring are.

b -> OK
nope (ba)
bb -> OK
nope (ba...)
nope (ab...)


Hint 3: When the ends differ

Say the substring starts with a and ends with something other than a. 
Try building t like this: all the non-a letters first, 
then all the as at the end.

Check it against Hint 1. 
Any proper prefix of s contains at least one a. 
What about the prefix of t with the same length, 
and what happens once that prefix reaches the as?


Hint 4: When the ends are the same

With exactly 2 distinct letters and s[l] = s[r], 
the answer is No. 
One way to see it: 
track (count of a in the s-prefix) minus (count of a in the t-prefix) 
as i goes up. It's a walk that has to hit 0 somewhere strictly inside.

With 3 or more distinct letters, the answer is Yes, 
because you can always build an irreducible anagram.


Hint 5: The final rule (spoiler)

The answer is Yes if any of these hold:

l == r
s[l] != s[r]
the substring has ≥ 3 distinct letters

Otherwise it's No.

Check it against the second example: "aabbbbbbc", 
query 2–4 = "abb": the ends differ, so Yes. 
Query 5–7 = "bbb": No.
"""
