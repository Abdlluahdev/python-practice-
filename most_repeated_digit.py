# Stage 1 (rewritten from memory): 
# the first working idea,with known problems.
# I split the problem into two parts:

#   Part 1: count how many times each 
#   digit appears (dict)
#   Part 2: find the highest count 
#   and return its digit

# Known issues:
#  - digits that appear
#    only once are NOT filtered out

#  - no input validation
#    (empty input, negative numbers)



def most_repeated_digit(digit):

  nums = str(digit)
  digit_counter = {}
  #part 1: count
  for num in nums:

    if num in digit_counter:

      digit_counter[num]+=1
    elif num not in digit_counter:

      digit_counter[num]=1

  List_keys = list(digit_counter)
  List_Vals = list(digit_counter.values())
  most_re =List_Vals[0]

  #part 2: find the largest value
  for count in List_Vals:
    if count  > most_re:
      most_re = count

  digit_index = List_Vals.index(most_re)
  return int(List_keys[digit_index])


print(most_repeated_digit(117778993))


