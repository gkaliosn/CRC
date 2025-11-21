import random
import time

#Generation of a random binary message of given length
def random_message(length):
    message = []
    for i in range(length):
        a = random.randint(0, 1)
        if a == 0:
            message.append(0)
        else:
            message.append(1)
    return message

#Generate the crc for the given message
def crc(message, poly):
    message_len = len(message)
    poly_len = len(poly)
    appended_message = message + [0] * (poly_len - 1)

    for i in range(message_len):
        if appended_message[i] == 1:
            for j in range(poly_len):
                appended_message[i + j] = appended_message[i + j] ^ poly[j]  # XOR

    crc = appended_message[message_len:]
    return crc

#"Transmision". Adding noise to the Message
def transmission(message, ber):
    noisy_message = message.copy()

    for i in range(len(message)):
        if random.random() < ber:
            if noisy_message[i] == 1:
                noisy_message[i] = 0
            else:
                noisy_message[i] = 1
    return noisy_message

#Checking if the remainder is 0 and there was no error in transmission
def validate_message(message, poly):
    message_len = len(message)
    poly_len = len(poly)

    received_message = message.copy()

    for i in range(message_len - poly_len + 1):
        if received_message[i] == 1:
            for j in range(poly_len):
                received_message[i + j] = received_message[i + j] ^ poly[j]  # XOR

    remainder = received_message[message_len - poly_len + 1:]
    for bit in remainder:
        if bit == 1:
            return 0
    return 1

#Constants
k = 20 #Message Length
P = [1, 1, 0, 1, 0, 1] #Polynomial
BER = 0.001 #Bit Error Rate
num_messages = 1000000
crc_messages = []
random.seed(time.time())

#Message Generation
for i in range(num_messages):
    message = random_message(k)
    crc_messages.append(message + crc(message, P))

#Error Detection
errors = 0
detected_errors = 0
for i in range(num_messages):
    received_message = transmission(crc_messages[i], BER)
    if crc_messages[i] != received_message:
        errors += 1 #Actual Errors
    if not validate_message(received_message, P):
        detected_errors += 1 #Only detected Errors

#Stat Calculation
error_rate = errors / num_messages
detection_rate = detected_errors / errors
undetected_rate = 1 - detection_rate

#Reveal
print(f'Error Rate: {error_rate * 100:.2f}%')
print(f'Detection Rate: {detection_rate * 100:.2f}%')
print(f'Undetected Error Rate: {undetected_rate * 100:.2f}%')