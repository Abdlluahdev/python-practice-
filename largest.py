# LEARNING NOTE:  working version of
# largest();ties are handled with >=

# History: first attempt used < (inverted),
# then > (ties uncovered), now >=.

def largest(a,b,c):

  #  a >= b: b cannot be the largest, so
  # only c can beat a

  # >= (not >) so ties go to this branch
  # instead of falling through.

      # a is the larger of (a, b)
      # check whether c beats it
  if a >= b:

    if c > a:
     return c

    else :
       return a

  # a >= b was false, so b > a is certain here.

  else:
    if c > b:
      return c

    else:
      return b

print(largest(5,5,5))
print(largest(7,7,3))
print(largest(10,15,7))

# Another solution
def largest_2(a,b,c):
  if a >= b and a >= c:
   return a

  elif  b > a and b >c:

   return b
  else:
   return c
print(largest_2(5,5,5))
print(largest_2(7,7,3))
print(largest_2(7,15,3))
