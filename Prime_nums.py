# prime_nums.py - version 2
# Idea: for each x, flag it as prime, then clear the flag if any y divides it.
# Fix: y reached x, and x % x == 0 marked every number as not prime;
#      `continue` now skips that case.
# Known issue: the inner loop runs to 100 with no early exit.

for x in range (2,101):  
  is_prime =True     
  
  for y in range(2,101):  
   
    if x % y ==0:   
     if x == y:
       continue
       
     is_prime =False  
      
  if is_prime:    
    print(x)
  