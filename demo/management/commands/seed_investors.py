from django.core.management.base import BaseCommand
from demo.services.seed_service import seed_investors


class Command(BaseCommand):
    def add_arguments(self, parser):
        parser.add_argument("--count", type=int, required=True)

    def handle(self, *args, **options):
        count = options["count"]
        seed_investors(count)
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} investors"))
