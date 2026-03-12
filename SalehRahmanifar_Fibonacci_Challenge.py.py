
#- Submit as YourName_Fibonacci_Challenge.py to Google Classroom


# Starting values for the Fibonacci sequence
n1 = 0 # first number in sequence 
n2 = 1 # second number of the sequence 

# How many terms to print
nterms = 100 # print 100 terms

# Check if the number of terms is valid
if nterms <= 0: #Check if the variable nterms is less than or equal to zero.
    print("Please enter a positive integer")
else:
    print("Fibonacci sequence:")
    count = 0
    while count < nterms:
        print(n1, end=' , ')
        nth = n1 + n2
        # Shift the values: n1 becomes n2, and n2 becomes nth
        n1 = n2
        n2 = nth
        count += 1
