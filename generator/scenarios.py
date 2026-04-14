import random

def salary_credit(accounts):
    for acc in accounts:
        accounts[acc] += random.uniform(20000, 50000)


def fraud_spike():
    return random.uniform(50000, 100000)


def is_peak_hour():
    return random.random() < 0.7  # 70% chance high activity