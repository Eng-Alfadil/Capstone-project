from django.core.management.base import BaseCommand

from resturant.models import Menu

DISHES = [
    {
        'title': 'Greek Salad',
        'price': '12.00',
        'inventory': 20,
        'image': 'img/greek salad.jpg',
        'description': 'Crisp lettuce, tomatoes, cucumber, olives and feta cheese with olive oil and oregano.',
    },
    {
        'title': 'Bruschetta',
        'price': '7.99',
        'inventory': 25,
        'image': 'img/Bruschetta.jpg',
        'description': 'Grilled bread rubbed with garlic and topped with fresh tomatoes, basil and olive oil.',
    },
    {
        'title': 'Lemon Dessert',
        'price': '5.99',
        'inventory': 15,
        'image': 'img/lemon dessert.jpg',
        'description': 'Traditional homemade lemon dessert made from our family recipe.',
    },
    {
        'title': 'Pasta',
        'price': '14.50',
        'inventory': 18,
        'image': 'img/pasta.jpg',
        'description': 'Fresh Italian pasta with a rich tomato sauce, herbs and parmesan.',
    },
    {
        'title': 'Grilled Fish',
        'price': '18.00',
        'inventory': 12,
        'image': 'img/Grilled fish.jpg',
        'description': 'Fresh fish grilled over charcoal, served with lemon and seasonal vegetables.',
    },
    {
        'title': 'Mixed Grill',
        'price': '19.50',
        'inventory': 10,
        'image': 'img/Grill.jpg',
        'description': 'A selection of grilled meats and vegetables in Turkish style.',
    },
]


class Command(BaseCommand):
    help = 'Load the Little Lemon dishes, or fill in missing images and descriptions.'

    def handle(self, *args, **options):
        created = 0
        updated = 0
        for dish in DISHES:
            obj = Menu.objects.filter(title__iexact=dish['title']).first()

            if obj is None:
                Menu.objects.create(
                    title=dish['title'],
                    price=dish['price'],
                    inventory=dish['inventory'],
                    image=dish['image'],
                    description=dish['description'],
                )
                created += 1
                continue

            changed = []
            if obj.image != dish['image']:
                obj.image = dish['image']
                changed.append('image')
            if not obj.description:
                obj.description = dish['description']
                changed.append('description')
            if changed:
                obj.save(update_fields=changed)
                updated += 1

        self.stdout.write(self.style.SUCCESS(
            f'{created} dish(es) added, {updated} dish(es) updated.'))