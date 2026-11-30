## 1. Sum of Digits at Even Positions
def sum_even_positions(n, position=1):
    if n == 0:
        return 0
    digit = n % 10
    if position % 2 == 0:
        return digit + sum_even_positions(n // 10, position + 1)
    else:
        return sum_even_positions(n // 10, position + 1)
print(sum_even_positions(583246))  # 12
##2. Reverse a Number Without Converting It to a String
def reverse_number(n, rev=0):
    if n == 0:
        return rev
    digit = n % 10
    rev = rev * 10 + digit
    return reverse_number(n // 10, rev)
print(reverse_number(4827))
## 3. Check Whether a String Is a Palindrome
def is_palindrome(s, start=0, end=None):
    if end is None:
        end = len(s) - 1
    if start >= end:
        return True
    if s[start] != s[end]:
        return False
    return is_palindrome(s, start + 1, end - 1)
print(is_palindrome("level"))
print(is_palindrome("hello"))