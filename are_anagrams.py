# anagram_checker.py
# Check if two strings are anagrams of each other

def are_anagrams(str1, str2):
    """Return True if two strings are anagrams."""
    return sorted(str1.replace(" ", "").lower()) == sorted(str2.replace(" ", "").lower())

if __name__ == "__main__":
    s1 = input("Enter first string: ")
    s2 = input("Enter second string: ")
    if are_anagrams(s1, s2):
        print("✅ The strings are anagrams!")
    else:
        print("❌ The strings are not anagrams.")
