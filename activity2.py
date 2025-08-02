# Program to reversea string using reccursion

def reversestring(s):

    # If only 1 char remains just return it
    if len(s) == 1:
        return s[0]
    
    first_char = s[0]
    # get the already reversed string first char to end
    return reversestring(s[1:]) + first_char

s = "Python"
print(reversestring(s))