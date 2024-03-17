def calculate_common_values_power(card_string):
    # Splitting the string based on ":" to get the part after "Card 1"
    split_card = card_string.split(':')

    # Extracting the identifier and parts after ":" based on "|"
    identifier = split_card[0].strip()
    card_data = split_card[1].split('|')

    # Splitting each part further based on spaces to create three lists
    list_1 = card_data[0].strip().split()
    list_2 = card_data[1].strip().split()

    # Convert lists to sets for easy intersection
    set_1 = set(list_1)
    set_2 = set(list_2)

    # Find the common values using set intersection
    common_values = list(set_1.intersection(set_2))

    #print("Common values:", common_values)

    power_value = 2 ** (len(common_values) - 1)
    return power_value
'''
# Given string
card_string = "Card 1: 41 48 83 86 17 | 83 86 6 31 17 9 48 53"

# Calculate 2^(len(common_values) - 1) for the provided card string
result = calculate_common_values_power(card_string)
print("Result:", result)
'''