from faker import Faker
from random import Random

fake = Faker()

def generate_valid_email():
    return fake.email()

random = Random()
def generate_invalid_email():
    return f"{random.randint(10000,99999)}.{random.randint(0,9999)}.ru"

