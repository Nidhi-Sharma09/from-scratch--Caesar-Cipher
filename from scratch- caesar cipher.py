#today i am going to build and antient way to encrypt and decrypt messages. 
# I will be using the caesar cipher method. T
# he caesar cipher is a type of substitution cipher in which each letter in the plaintext is shifted
# a certain number of places down or up the alphabet.

#like if i write hello as my message and my number of shifts is 3 then the encrypted message will be khoor.
#lets get started.

# Caesar Cipher Program

alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

# User input
user_encode = input("Write your message: ").lower()
shift_amount = int(input("Write the number of shifts you want to use: "))
code=8482

# Encode function
def shift_encode(user_encode, shift_amount):
    encoded_message = ""

    for i in user_encode:
        if i in alphabet:
            position = alphabet.index(i)
            new_position = (position + shift_amount) % 26
            encoded_message += alphabet[new_position]

    return encoded_message


# Decode function
def shift_decode(encoded_message, shift_amount):
    decoded_message = ""

    for i in encoded_message:
        if i in alphabet:
            position = alphabet.index(i)
            new_position = (position - shift_amount) % 26
            decoded_message += alphabet[new_position]

    return decoded_message


# Store encoded message
encoded_message = shift_encode(user_encode, shift_amount)
print(f"message is: {encoded_message}")


# Ask for decode
decode = int(input("enter the secret code to decode your message: "))

if decode == code:
    decoded_message = shift_decode(encoded_message, shift_amount)
    print(f"Your decoded message is: {decoded_message}")
else:
    print("Thank you for using my program")
8482

'''in this program i have used the caesar cipher method to encrypt and decrypt messages.
I have also added a secret code to decode the message. If the user enters the correct code, the program will decode the message.
 If not, it will thank the user for using the program.
 in this i have used function mentioned as def, 
 def is here to create reusable blocks of code, i have defined how to take the message and shift it to encode and decode the message.
 that process u have describe through def '''
