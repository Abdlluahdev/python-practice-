# Stage 3 (rewritten from memory):the code works 
# Fixed from stage 2:
#   - RuntimeError: deleting from a dict while
#     looping over it changes its size, so I
#     loop over a copy of the keys list(...)

#   - NameError: print was outside the try, so it
#     ran even when the input failed; moved inside
#   - Indentation: digit_index and return were
#     inside the loop, so return ended the function
#     after the first count (112223 gave 1, not 2)
# Known issue: try still wraps the whole function
# Complexity: Time O(n), Space O(n)
# (n = number of digits in the input)
#  Next: narrow the try to the input line only

try:
 def most_repeated_digit(digit):

   nums = str(digit)
   digit_counter = {}
   #part 1: count
   for num in nums:

     if num in digit_counter:

       digit_counter[num]+=1
      
     else:
       digit_counter[num]=1
      
   for key in list(digit_counter):
     
      if digit_counter [key] < 2:
        
        digit_counter.pop(key)
  
   if len(digit_counter) < 1:
    
      return "an empty dict"
  
   List_keys = list(digit_counter)
   List_Vals = list(digit_counter.values())
  
   most_re =List_Vals[0]

   for count in List_Vals:
     if count  > most_re:
         most_re = count

   digit_index = List_Vals.index(most_re)
   return int(List_keys[digit_index])
 digit = int(input("Enter a number:"))
 print(most_repeated_digit(digit))
except ValueError:
  print("Enter a whole and right number")



