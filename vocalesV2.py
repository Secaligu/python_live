word = input("Enter a word: ").lower().strip()

vocales = ('a', 'e', 'i', 'o', 'u')

vowel_count = 0

for char in word:
    if char in vocales:
        vowel_count += 1
print(f'vocal:', {vowel_count})