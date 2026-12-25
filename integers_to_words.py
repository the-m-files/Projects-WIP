if __name__ == "__main__":

    #integer to words
    def nums_teens_values(num):
        if num == 11:
            return "eleven"
        elif num == 12:
            return "twelve"
        elif num == 13:
            return "thirteen"
        elif num == 15:
            return "fifteen"
        else:  
            if num <= 10:
                return ones_place[num]
            else:
                return ones_place[(num%10)] + "teen"
    def rest_of_numbers(num):
        digits = list(tuple(str(num)))
        return tens_place[int(digits[0])-2] +" "+ ones_place[int(digits[1])]

    def integer_to_words(num):
        if num < 20:
            return nums_teens_values(num)
        else:
            return rest_of_numbers(num)

    ones_place = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
    tens_place = ["twenty", "thirty", "fourty", "fifty", "sixty", "seventy", "eighty", "ninety"]

    uinput = int(input("enter the integer you want to convert to word form(no decimals or random zeros infront): "))

    print(integer_to_words(uinput))

else:
    def nums_teens_values(num):
        if num == 11:
            return "eleven"
        elif num == 12:
            return "twelve"
        elif num == 13:
            return "thirteen"
        elif num == 15:
            return "fifteen"
        else:  
            if num <= 10:
                return ones_place[num]
            else:
                return ones_place[(num%10)] + "teen"
    def rest_of_numbers(num):
        digits = list(tuple(str(num)))
        return tens_place[int(digits[0])-2] +" "+ ones_place[int(digits[1])]

    def integer_to_words(num):
        if num < 20:
            return nums_teens_values(num)
        else:
            return rest_of_numbers(num)

    ones_place = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
    tens_place = ["twenty", "thirty", "fourty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    print("imported integer to word form module successfully")
