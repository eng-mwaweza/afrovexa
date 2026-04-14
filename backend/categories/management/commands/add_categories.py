from django.core.management.base import BaseCommand
from categories.models import Category

class Command(BaseCommand):
    help = 'Add default categories for Afrovexa'

    def handle(self, *args, **kwargs):
        categories = [
            {'name': 'Technology', 'slug': 'tech', 'icon': 'fa-microchip', 'description': 'Latest tech news and innovations'},
            {'name': 'Business', 'slug': 'business', 'icon': 'fa-chart-line', 'description': 'Business and finance insights'},
            {'name': 'Entertainment', 'slug': 'entertainment', 'icon': 'fa-film', 'description': 'Music, movies, and lifestyle'},
            {'name': 'Sports', 'slug': 'sports', 'icon': 'fa-futbol', 'description': 'Sports news and updates'},
            {'name': 'AI & Innovation', 'slug': 'ai-innovation', 'icon': 'fa-robot', 'description': 'Artificial Intelligence and future tech'},
            {'name': 'Lifestyle', 'slug': 'lifestyle', 'icon': 'fa-heart', 'description': 'Lifestyle and culture'},
        ]
        
        for cat in categories:
            Category.objects.get_or_create(
                name=cat['name'],
                defaults={
                    'slug': cat['slug'],
                    'icon': cat['icon'],
                    'description': cat['description']
                }
            )
            self.stdout.write(f"Created/Updated category: {cat['name']}")
        
        self.stdout.write(self.style.SUCCESS('Successfully added all categories!'))