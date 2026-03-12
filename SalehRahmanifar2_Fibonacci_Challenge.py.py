def fibonacci_iterative(n):
    """
    Calculate the nth Fibonacci number using an iterative approach.
    
    Args:
        n (int): The position in the Fibonacci sequence (starting from 0)
    
    Returns:
        int: The nth Fibonacci number
    """
    # Handle negative input
    if n < 0:
        return None
    
    # Base Case: F(0) = 0
    if n == 0:
        return 0
    
    # Base Case: F(1) = 1
    if n == 1:
        return 1
    
    # Initialize the first two Fibonacci numbers
    # prev2 holds F(i-2) and prev1 holds F(i-1)
    prev2 = 0  # F(0)
    prev1 = 1  # F(1)
    
    # Calculate from F(2) up to F(n)
    for _ in range(2, n + 1):
        # Calculate the current Fibonacci number: F(i) = F(i-1) + F(i-2)
        current = prev1 + prev2
        
        # Update the previous two numbers for the next iteration
        prev2 = prev1            
        prev1 = current          
    
    return prev1


def fibonacci_recursive(n):
    """
    Calculate the nth Fibonacci number using a recursive approach.
    
    Args:
        n (int): The position in the Fibonacci sequence (starting from 0)
    
    Returns:
        int: The nth Fibonacci number
    """
    if n < 0:
        return None  # Invalid input
    
    # Base Case: F(0) = 0
    if n == 0:
        return 0
    
    # Base Case: F(1) = 1
    if n == 1:
        return 1
    
    # Recursive case: F(n) = F(n-1) + F(n-2)
    # The pure recursive solution involves repeated calculations for the same numbers,
    # leading to exponential time complexity O(2^n).
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)
# 


def fibonacci_sequence(n):
    """
    Generate a list of the first n Fibonacci numbers.
    
    Args:
        n (int): Number of Fibonacci numbers to generate
    
    Returns:
        list: A list containing the first n Fibonacci numbers
    """
    if n <= 0:
        return []
    
    sequence = []
    # Loop from 0 to n-1 to get the first n numbers (F(0), F(1), ..., F(n-1))
    for i in range(n):
        # We use the efficient iterative method for each calculation
        f_num = fibonacci_iterative(i)
        sequence.append(f_num)
        
    return sequence


def run_tests():
    """
    Test all the Fibonacci functions.
    This will help you verify that your implementation is correct.
    """
    print("=" * 50)
    print("Testing Fibonacci Functions")
    print("=" * 50)
    
    # Test fibonacci_iterative
    print("\n📊 Testing fibonacci_iterative:")
    test_cases_single = [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (5, 5),
        (10, 55),
        (15, 610)
    ]
    
    all_passed = True
    for n, expected in test_cases_single:
        result = fibonacci_iterative(n)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        if result != expected:
            all_passed = False
        print(f"  F({n}) = {result} (expected {expected}) {status}")
    
    # Test fibonacci_recursive
    print("\n🔄 Testing fibonacci_recursive:")
    # We test only smaller values for the recursive function due to its high time complexity
    for n, expected in test_cases_single[:6]:  
        result = fibonacci_recursive(n)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        if result != expected:
            all_passed = False
        print(f"  F({n}) = {result} (expected {expected}) {status}")
    
    # Test fibonacci_sequence
    print("\n📝 Testing fibonacci_sequence:")
    sequence_tests = [
        (5, [0, 1, 1, 2, 3]),
        (8, [0, 1, 1, 2, 3, 5, 8, 13]),
        (10, [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])
    ]
    
    for n, expected in sequence_tests:
        result = fibonacci_sequence(n)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        if result != expected:
            all_passed = False
        print(f"  First {n} numbers: {result}")
        print(f"  Expected:          {expected} {status}")
    
    # Print final result
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 Congratulations! All tests passed!")
        print("You've successfully implemented the Fibonacci functions!")
    else:
        print("⚠️  Some tests failed. Review your code and try again.")
    print("=" * 50)


if __name__ == "__main__":
    # Run the test suite
    run_tests()
    
    # Optional: Demonstrate the sequence
    print("\n🌟 Fibonacci Sequence Demonstration:")
    print("First 15 Fibonacci numbers:")
    demo_sequence = fibonacci_sequence(15)
    print(demo_sequence)
