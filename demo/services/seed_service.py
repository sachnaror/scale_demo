# demo/services/seed_service.py
import random
import string
from demo.models import Investor
from django.db import transaction

BATCH_SIZE = 5000


def generate_name():
    return "".join(random.choices(string.ascii_letters, k=8))


@transaction.atomic
def seed_investors(count: int):
    Investor.objects.all().delete()

    created = 0
    while created < count:
        batch = [
            Investor(
                name=generate_name(),
                email="test@mail.com",
                amount=random.uniform(1000, 50000),
            )
            for _ in range(min(BATCH_SIZE, count - created))
        ]
        Investor.objects.bulk_create(batch, batch_size=BATCH_SIZE)
        created += len(batch)
