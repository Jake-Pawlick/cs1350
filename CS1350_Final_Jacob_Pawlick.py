#     Problem 1: Dictionary: Spending by Category



def total_by_category(purchases):
    totals = {}

    for category, amount in purchases:
        totals[category] = totals.get(category, 0) + amount

    return totals


purchases = [
    ("food", 12.5),
    ("books", 30.0),
    ("food", 7.5),
    ("games", 20.0),
    ("books", 15.0),
]

print(total_by_category(purchases))



#     Problem 2: Sets: Class Roster Comparison



def compare_rosters(cs, math):
    cs_set = set(cs)
    math_set = set(math)

    both = sorted(cs_set & math_set)
    either = sorted(cs_set | math_set)
    exactly_one = sorted(cs_set ^ math_set)

    result = {
        "both": both,
        "either": either,
        "exactly_one": exactly_one
    }

    return result


cs = ["alice", "bob", "carol", "dave"]
math = ["carol", "eve", "alice", "frank"]

print(compare_rosters(cs, math))



#     Problem 5: Recursion: Palindrome Check



def is_palindrome(s):
    # Base case: empty strings and one-character strings are palindromes
    if len(s) <= 1:
        return True

    # If the first and last characters don't match, it is not a palindrome
    if s[0] != s[-1]:
        return False

    # Recursive case: check the string without the first and last characters
    return is_palindrome(s[1:-1])


print(is_palindrome("racecar"))
print(is_palindrome("abba"))
print(is_palindrome("hello"))
print(is_palindrome("abca"))
print(is_palindrome("a"))
print(is_palindrome(""))