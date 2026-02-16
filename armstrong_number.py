class ArmstrongNumber(object):
    def __init__(self, number):
        self.original_num = number

    def is_armstrong(self):
        # 0 is considered an Armstrong number
        if self.original_num == 0:
            return True

        # Count the number of digits in the number
        counting_num = self.original_num
        digit_count = 0
        while counting_num > 0:
            digit_count += 1
            counting_num //= 10

        # Calculate the sum of each digit raised to the power of digit_count
        working_num = self.original_num
        digit_power_sum = 0
        while working_num > 0:
            last_digit = working_num % 10
            digit_power_sum += last_digit ** digit_count
            working_num //= 10
        return self.original_num == digit_power_sum

num = 1634
armstrong_number = ArmstrongNumber(num)
print(armstrong_number.is_armstrong())