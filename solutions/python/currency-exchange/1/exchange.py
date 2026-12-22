"""Functions for calculating steps in exchanging currency."""

def exchange_money(budget, exchange_rate):
    """Returns the value of the exchanged value"""
    return budget / exchange_rate

def get_change(budget, exchanging_value):
    """Returns the value of change after exchanging"""
    return budget - exchanging_value

def get_value_of_bills(denomination, number_of_bills):
    """Returns the total value of bills"""
    return denomination * number_of_bills

def get_number_of_bills(amount, denomination):
    """Returns the number of bills that you receive"""
    return amount // denomination

def get_leftover_of_bills(amount, denomination):
    """Returns the value that can not be given back"""
    return amount % denomination

def exchangeable_value(budget, exchange_rate, spread, denomination):
    """"""
    new_rate = exchange_rate * (1 + (spread / 100))
    number_of_bills = (budget / new_rate) // denomination
    return int(number_of_bills * denomination)