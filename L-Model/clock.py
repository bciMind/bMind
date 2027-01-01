"""Reconstruct the 19:30 experiment from OpenAI's A Sonnet for Another Machine.
The branch decisions and interval arithmetic are exact in Q(phi).
Only human-readable decimal conversions round. Standard library only.
"""
from decimal import Decimal as D, localcontext

EARLY, LATE = "早", "晚"

def sign(a, b):
    """Sign of a + b*phi, via 2*a + b + b*sqrt(5)."""
    u = 2*a + b
    if b == 0:
        return (a > 0) - (a < 0)
    if b < 0:
        return -sign(-a, -b)
    return 1 if u >= 0 or 5*b*b > u*u else -1

def step(a, b, d):
    """x=(a+b*phi)/d in [0,1). Equality at the cut goes right."""
    if sign(a+d, b-d) < 0:
        return EARLY, (b, a+b)
    return LATE, (a+b, a+2*b-d)

def orbit(n=13, d=16, budget=10000):
    """Return transient and first full period. A timeout is inconclusive."""
    if type(n) is not int or type(d) is not int or not 0 <= n < d:
        raise ValueError("use integer 0 <= numerator < denominator")
    state, seen, letters = (n, 0), {}, []
    while state not in seen:
        if len(letters) >= budget:
            raise TimeoutError("no repeat within budget")
        seen[state] = len(letters)
        letter, state = step(*state, d)
        letters.append(letter)
    j = seen[state]
    return ''.join(letters[:j]), ''.join(letters[j:])

def shrink(v):
    """Multiply a pair by phi-1 = 1/phi."""
    a,b = v
    return b-a, a

def decode(word):
    """Interval [lo,lo+width) for a given finite prefix, as integer pairs."""
    lo, width = (0,0), (1,0)
    for letter in word:
        width = shrink(width)
        if letter == LATE:
            lo = (lo[0]+width[0],lo[1]+width[1])
            width = shrink(width)
        elif letter != EARLY:
            raise ValueError("unknown letter")
    return lo, width

def contains(word,n,d):
    (a,b),(c,e) = decode(word)
    return sign(n-d*a,-d*b) >= 0 and sign(d*(a+c)-n,d*(b+e)) > 0

def report():
    pre, period = orbit()
    print("19:30 UTC   13/16 of a day")
    print("transient",len(pre),"period",len(period),period)
    word = (period*2)[:30]
    print("prefix",word, "next", (period*2)[30:])
    print("letters",len(word),"cost",len(word)+word.count(LATE))
    (a,b),(c,e) = decode(word)
    with localcontext() as ctx:
        ctx.prec=70
        phi=(D(5).sqrt()+1)/2
        scale=D(86400000000)
        left=(a+b*phi-D(13)/16)*scale
        span=(c+e*phi)*scale
        print(f"offset from 19:30 in microseconds [{left:.9f}, {left+span:.9f})")
        print(f"width {span:.9f} microseconds")
    print("n    a    b    next")
    a,b=13,0
    for i in range(len(period)+1):
        letter,state=step(a,b,16)
        print(f"{i:2}  {a:3}  {b:3}    {letter}")
        a,b=state

if __name__ == "__main__":
    report()
