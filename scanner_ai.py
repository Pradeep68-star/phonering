import os
os.environ["PYTHONIOENCODING"] = "utf-8"

import cv2
import easyocr
import re
import phonenumbers
import webbrowser

# Initialize EasyOCR reader
reader = easyocr.Reader(['en'])

# Load image
image = cv2.imread("poster.jpg")

if image is None:
    print("Image not found")
    exit()

# Convert BGR → RGB
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Run AI OCR
results = reader.readtext(image_rgb)

print("\nDetected Text:\n")

text_data = ""

for (bbox, text, prob) in results:
    print(text)
    text_data += " " + text

# Regex for phone numbers
phone_pattern = r'\+?\d{10,13}'

matches = re.findall(phone_pattern, text_data)

print("\nPossible Numbers:\n", matches)

valid_numbers = []

# Validate numbers
for num in matches:
    try:
        parsed = phonenumbers.parse(num, "IN")
        if phonenumbers.is_valid_number(parsed):
            formatted = phonenumbers.format_number(
                parsed, phonenumbers.PhoneNumberFormat.E164
            )
            valid_numbers.append(formatted)
    except:
        pass

print("\nValid Numbers Found:\n")

for i, number in enumerate(valid_numbers):
    print(i+1, number)

# Call option
if valid_numbers:
    choice = int(input("\nEnter number index to call: ")) - 1
    number = valid_numbers[choice]

    webbrowser.open(f"tel:{number}")

else:
    print("No valid phone numbers detected.")