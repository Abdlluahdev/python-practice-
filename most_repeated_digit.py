# Stage 2 (rewritten from memory): added 
# filtering and input handling
# Changes from stage 1:

#   - filter out digits that 
#     appear less than twice (pop)
#   - return a message if no digit is repeated
#   - added try/except for non-numeric input

# Known issues (intentional):
#   - try wraps the whole function,
#     it should only wrap the input line
#   - RuntimeError: dict size changes
#     while looping over it directly
#   - the loop variable "count" 
#     actually holds a digit (misleading name)
# Next: narrow the try, 
#      loop over list(digit_counter), 
#      rename the variable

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
      
   for count in digit_counter:
     
      if digit_counter [count] < 2:
        
        digit_counter.pop(count)
  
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
except ValueError:
  print("Enter a whole number")
print(most_repeated_digit(digit))


