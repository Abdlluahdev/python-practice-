# prime_nums.py - version 1 (known bug: prints nothing)
#
# Goal: print all prime numbers from 2 to 100.
# Idea: for each x, assume it is prime (is_prime = True), then try
#       dividing it by every y. If any y divides x with remainder 0,
#       x is not prime, so flip the flag to False.
#       After the inner loop, print x only if the flag is still True.
#
# BUG: the inner loop goes up to 100, so it reaches y == x.
#      x % x is always 0, so every number is marked as not prime
#      and nothing is printed.
#      Fix idea: stop the inner loop before it reaches x.

for x in range (2,101):  # candidates: 2..100

  is_prime =True     # assume prime until a divisor is found

  for y in range(2,101):  # BUG: should stop before x

   if x % y ==0:   # y divides x with no remainder

    is_prime =False  # found a divisor, so x is not prime

  if is_prime:    # still True only if no divisor was found
    print(x)

