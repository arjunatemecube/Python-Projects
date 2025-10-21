from faker import Faker
fake = Faker()

def generate_fake_profile():
    profile = {
        "name": fake.name(),
        "address": fake.address(),
        "email": fake.email(),
        "phone_number": fake.phone_number(),
        "job": fake.job(),
        "company": fake.company(),
        "birthdate": fake.date_of_birth().isoformat()
    }
    return profile