
numeral_input = input ("Enter the Roman Numerals you want to convert: ")
def roman_to_int(numeral):
    final_answer = 0
    if "CM" in numeral:
      final_answer += 900
      numeral = numeral.replace("CM", "")
    if "CD" in numeral:
      final_answer += 400
      numeral = numeral.replace("CD", "")
    if "XC" in numeral:
      final_answer += 90
      numeral = numeral.replace("XC", "")
    if "XL" in numeral:
      final_answer += 40
      numeral = numeral.replace("XL", "")
    if "IX" in numeral:
      final_answer += 9
      numeral = numeral.replace("IX", "")
    if "IV" in numeral:
      final_answer += 4
      numeral = numeral.replace("IV", "")
    for i in numeral:
      if i == "M":
        final_answer += 1000
      elif i == "D":
        final_answer += 500
      elif i == "C":
        final_answer += 100
      elif i == "L":
        final_answer += 50
      elif i == "X":
        final_answer += 10
      elif i == "V":
        final_answer += 5
      elif i == "I":
        final_answer += 1
    print("The roman numerals you entered translates to: " + str(final_answer) + "!")  

roman_to_int(numeral_input)

number_input = int(input("Enter the number you want to convert (1 - 3999): "))

def int_to_roman(number):
    final_num = ""

    # Thousands
    if number >= 1000:
        count = number // 1000
        final_num += "M" * count
        number %= 1000

    # Hundreds
    if number >= 900:
        final_num += "CM"
        number -= 900
    elif number >= 500:
        final_num += "D"
        number -= 500
        final_num += "C" * (number // 100)
        number %= 100
    elif number >= 400:
        final_num += "CD"
        number -= 400
    elif number >= 100:
        count = number // 100
        final_num += "C" * count
        number %= 100

    # Tens
    if number >= 90:
        final_num += "XC"
        number -= 90
    elif number >= 50:
        final_num += "L"
        number -= 50
        final_num += "X" * (number // 10)
        number %= 10
    elif number >= 40:
        final_num += "XL"
        number -= 40
    elif number >= 10:
        count = number // 10
        final_num += "X" * count
        number %= 10

    # Ones
    if number == 9:
        final_num += "IX"
    elif number >= 5:
        final_num += "V"
        final_num += "I" * (number - 5)
    elif number == 4:
        final_num += "IV"
    elif number >= 1:
        final_num += "I" * number
    print("The number corresponds to the following roman numeral: " + final_num)
 
int_to_roman(number_input)





