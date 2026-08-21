import time

password = input("Set a numeric password: ")

print("Password set successfully!")
print("\nAccessing data...\n")

length = len(password)

attempts = 0

for number in range(10 ** length):

    guess = str(number).zfill(length)

    print(guess)

    attempts += 1

    time.sleep(0.05)

    if guess == password:
        print("\nPassword found:", guess)
        print("Attempts:", attempts)
        break
