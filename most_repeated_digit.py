# Stage 4 (rewritten from memory): final version
# Fixed from stage 3:
#  - try now wraps only the input line, and the 
#    call moved to else, so it runs only if the
#    input succeeded
#  - function moved out of the try block
#  - "if not digit_counter" instead of
#     len(digit_counter) < 1
#  - comments added to explain each loop 
# No known issue.
# Complexity: Time O(n), Space O(n)
# (n = number of digits in the input)
# Note: on a tie, the digit that appeared first wins


def most_repeated_digit(digit):

   nums = str(digit)
   digit_counter = {}
   # count how many times each digit appears
   for num in nums:
     if num in digit_counter:

       digit_counter[num]+=1
     else:
       digit_counter[num]=1
   # remove digits that appear
   # less than twice 
   # (loop over a copy of the
   #keys so deleting is safe)
   for key in list(digit_counter):
     
      if digit_counter [key] < 2:
        
        digit_counter.pop(key)
   # empty dict means no digit 
   # is repeated
   if not digit_counter:
    
      return "an empty dict"
   # split into digits (keys) and their 
   # counts (values)
   List_keys = list(digit_counter)
   List_Vals = list(digit_counter.values())
  
   most_re =List_Vals[0]
   # find the highest count 
   for count in List_Vals:
     if count  > most_re:
         most_re = count      
   # the digit at the same position as the highest count
   # (first one wins if there is a tie)
  
   digit_index = List_Vals.index(most_re)
   return int(List_keys[digit_index])

try:
  digit = int(input("Enter a number:"))
except ValueError:
  print("Enter a whole and right number")
else:
  print(most_repeated_digit(digit))