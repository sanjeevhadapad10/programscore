import sys

# Check if user provided scores as command-line arguments
if len(sys.argv) > 1:
    script_name = sys.argv[0]
    scores = list(map(int, sys.argv[1:]))     # all arguments after script name
    print("User provided input values:")
else:
    script_name = sys.argv[0]
    scores = [50, 60, 70, 80]                 # default scores
    print("No input given -- using default values:")

# Calculate sum and average
total = sum(scores)
average = total / len(scores)

# Display results
print("Script Name:", script_name)
print("Scores:", scores)
print("Sum of scores:", total)
print("Average of scores:", average)