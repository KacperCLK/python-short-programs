# Birthday Message in Binary Code

message = "Niech Twój kod będzie czysty, a błędy łatwe do znalezienia i oby Twoje kompilacje zawsze kończyły się sukcesem!"

# Convert message to binary
binary_message = ' '.join(format(ord(char), '08b') for char in message)

# Display the binary message
print("Happy 20th Birthday! Here's your binary-coded message:")
print(binary_message)

# (Hint: You can decode it using ASCII binary to text converter!)
