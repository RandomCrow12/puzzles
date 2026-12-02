def isAnagram(s: str, t: str) -> bool:
    s2 = sorted(s)
    t2 = sorted(t)
    if s == t: 
        return True
    else:
        return False

print(isAnagram("a","b"))