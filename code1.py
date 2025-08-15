# Given encrypted text and deck order
encrypted_text = "grtskyoufhvdcjxd"
deck = [10, 8, 1, 15, 19, 13, 16, 7, 'B', 11, 'A', 2, 14, 12, 3, 20, 4, 17, 5, 9, 18, 6]

# Extract only valid numeric positions from deck (ignoring 'A' and 'B')
deck_filtered = [num for num in deck if isinstance(num, int)][:len(encrypted_text)]

# Create a decrypted text list with the same length as encrypted text
decrypted_text = [''] * len(encrypted_text)

# Reorder the characters based on the deck values
for i, pos in enumerate(deck_filtered):
    if 1 <= pos <= len(encrypted_text):  # Ensure index is within range
        decrypted_text[pos - 1] = encrypted_text[i]

# Join the decrypted message
decrypted_message = ''.join(decrypted_text)
decrypted_message