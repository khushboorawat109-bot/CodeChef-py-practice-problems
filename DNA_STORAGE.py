"""DNA Storage
For encoding an even-length binary string into a sequence of
 A, T, C, and G, we iterate from left to right and replace the
 characters as follows:

00 is replaced with A
01 is replaced with T
10 is replaced with C
11 is replaced with G
Given a binary string S of length N (N is even), find the encoded sequence."""
def encode(S):
    result = ""
    for i in range(0, len(S), 2):
        pair = S[i:i+2]
        if pair == "00":
            result += "A"
        elif pair == "01":
            result += "T"
        elif pair == "10":
            result += "C"
        elif pair == "11":
            result += "G"
    return result

# Example usage:
binary_string = "00011011"      
encoded_sequence = encode(binary_string)
print(encoded_sequence)  # Output: "ATCG"   


