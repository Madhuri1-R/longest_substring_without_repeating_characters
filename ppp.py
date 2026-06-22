# Longest Substring Without Repeating Characters

def longest_substring(s):

    seen = {}

    start = 0
    max_length = 0

    for end in range(len(s)):

        if s[end] in seen and seen[s[end]] >= start:
            start = seen[s[end]] + 1

        seen[s[end]] = end

        length = end - start + 1

        if length > max_length:
            max_length = length

    return max_length


s = input("Enter a string: ")

result = longest_substring(s)

print("Length of longest substring is:", result)