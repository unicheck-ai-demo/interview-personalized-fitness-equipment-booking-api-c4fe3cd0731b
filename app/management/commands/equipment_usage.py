import json

from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Show hourly equipment usage summary for a given equipment and date'

    def add_arguments(self, parser):
        parser.add_argument('equipment_id', type=int)
        parser.add_argument('date', type=str, help='Date in YYYY-MM-DD format')

    def handle(self, *args, **options):
        usage = {}
        self.stdout.write(json.dumps(usage))
