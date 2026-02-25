"""
Management command to seed the database with sample blog data.

Usage:
    python manage.py seed_blog
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from blog.models import Category, Post, Comment


class Command(BaseCommand):
    help = 'Seeds the database with sample categories, users, posts, and comments'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...\n')

        # ── Create Categories ──
        categories_data = ['Technology', 'Travel', 'Food', 'Lifestyle', 'Programming']
        categories = {}
        for name in categories_data:
            cat, created = Category.objects.get_or_create(name=name)
            categories[name] = cat
            status = 'Created' if created else 'Exists'
            self.stdout.write(f'  Category: {name} — {status}')

        # ── Create Users ──
        users_data = [
            {'username': 'alice', 'email': 'alice@example.com', 'password': 'BlogPass@123'},
            {'username': 'bob', 'email': 'bob@example.com', 'password': 'BlogPass@123'},
            {'username': 'charlie', 'email': 'charlie@example.com', 'password': 'BlogPass@123'},
        ]
        users = {}
        for data in users_data:
            user, created = User.objects.get_or_create(
                username=data['username'],
                defaults={'email': data['email']},
            )
            if created:
                user.set_password(data['password'])
                user.save()
            users[data['username']] = user
            status = 'Created' if created else 'Exists'
            self.stdout.write(f'  User: {data["username"]} — {status}')

        # ── Create Posts ──
        posts_data = [
            {
                'title': 'Getting Started with Django',
                'content': (
                    'Django is a high-level Python web framework that encourages rapid '
                    'development and clean, pragmatic design. Built by experienced developers, '
                    'it takes care of much of the hassle of web development, so you can focus '
                    'on writing your app without needing to reinvent the wheel.\n\n'
                    'In this post, we will walk through the basics of setting up a Django '
                    'project, creating models, views, and templates. Django follows the '
                    'Model-View-Template (MVT) architectural pattern which helps in organizing '
                    'code efficiently.\n\n'
                    'Key features of Django include:\n'
                    '- Object-Relational Mapping (ORM)\n'
                    '- Built-in admin interface\n'
                    '- URL routing\n'
                    '- Template engine\n'
                    '- Form handling and validation\n'
                    '- Authentication system'
                ),
                'author': 'alice',
                'category': 'Programming',
                'status': 'published',
            },
            {
                'title': 'Top 10 Travel Destinations for 2026',
                'content': (
                    'Planning your next adventure? Here are the top 10 travel destinations '
                    'that should be on your bucket list for 2026.\n\n'
                    '1. Kyoto, Japan — Experience the cherry blossoms and ancient temples\n'
                    '2. Santorini, Greece — Stunning sunsets and white-washed buildings\n'
                    '3. Banff, Canada — Breathtaking mountain landscapes\n'
                    '4. Marrakech, Morocco — Vibrant markets and rich culture\n'
                    '5. Queenstown, New Zealand — Adventure sports capital\n'
                    '6. Reykjavik, Iceland — Northern lights and geothermal springs\n'
                    '7. Dubrovnik, Croatia — Medieval walls and Adriatic coastline\n'
                    '8. Jaipur, India — The Pink City with royal palaces\n'
                    '9. Cape Town, South Africa — Table Mountain and coastal beauty\n'
                    '10. Lisbon, Portugal — Historic charm and amazing food\n\n'
                    'Each destination offers unique experiences that will create lasting memories.'
                ),
                'author': 'bob',
                'category': 'Travel',
                'status': 'published',
            },
            {
                'title': 'The Art of Making Perfect Pasta',
                'content': (
                    'Pasta is one of the most beloved dishes worldwide, and making it from '
                    'scratch is easier than you might think. Here is a guide to creating '
                    'restaurant-quality pasta at home.\n\n'
                    'Ingredients:\n'
                    '- 2 cups all-purpose flour\n'
                    '- 3 large eggs\n'
                    '- 1 tablespoon olive oil\n'
                    '- A pinch of salt\n\n'
                    'Instructions:\n'
                    '1. Create a well in the center of the flour on a clean surface\n'
                    '2. Crack the eggs into the well and add olive oil and salt\n'
                    '3. Gradually mix the flour into the eggs using a fork\n'
                    '4. Knead the dough for 8-10 minutes until smooth and elastic\n'
                    '5. Wrap in plastic and rest for 30 minutes\n'
                    '6. Roll out and cut into your desired shape\n\n'
                    'The secret to great pasta is in the simplicity of the ingredients and '
                    'the time you invest in kneading the dough properly.'
                ),
                'author': 'charlie',
                'category': 'Food',
                'status': 'published',
            },
            {
                'title': 'Understanding Python Decorators',
                'content': (
                    'Decorators are one of the most powerful features in Python. They allow '
                    'you to modify the behavior of functions or classes without changing their '
                    'source code.\n\n'
                    'A decorator is essentially a function that takes another function as an '
                    'argument and extends its behavior. Here is a simple example:\n\n'
                    'def my_decorator(func):\n'
                    '    def wrapper():\n'
                    '        print("Before the function call")\n'
                    '        func()\n'
                    '        print("After the function call")\n'
                    '    return wrapper\n\n'
                    '@my_decorator\n'
                    'def say_hello():\n'
                    '    print("Hello!")\n\n'
                    'When you call say_hello(), it will print all three messages. Decorators '
                    'are widely used in Django for views (@login_required, @csrf_exempt) and '
                    'are fundamental to understanding how Django works under the hood.'
                ),
                'author': 'alice',
                'category': 'Programming',
                'status': 'published',
            },
            {
                'title': '5 Morning Habits for a Productive Day',
                'content': (
                    'Starting your day right can dramatically improve your productivity and '
                    'overall well-being. Here are five morning habits that successful people '
                    'swear by:\n\n'
                    '1. Wake Up Early — Give yourself extra time to prepare for the day\n'
                    '2. Exercise — Even 20 minutes of movement boosts energy levels\n'
                    '3. Mindful Meditation — Clear your mind and set intentions\n'
                    '4. Healthy Breakfast — Fuel your body with nutritious food\n'
                    '5. Plan Your Day — Write down your top 3 priorities\n\n'
                    'Remember, consistency is key. It takes about 21 days to form a new habit, '
                    'so be patient with yourself as you build these routines into your morning.'
                ),
                'author': 'bob',
                'category': 'Lifestyle',
                'status': 'published',
            },
            {
                'title': 'Introduction to REST APIs',
                'content': (
                    'REST (Representational State Transfer) is an architectural style for '
                    'designing networked applications. RESTful APIs use HTTP methods to '
                    'perform CRUD operations on resources.\n\n'
                    'The main HTTP methods used in REST APIs are:\n'
                    '- GET — Retrieve a resource\n'
                    '- POST — Create a new resource\n'
                    '- PUT — Update an existing resource\n'
                    '- DELETE — Remove a resource\n\n'
                    'Key principles of REST:\n'
                    '- Stateless communication\n'
                    '- Resource-based URLs\n'
                    '- Use of standard HTTP status codes\n'
                    '- Support for multiple data formats (JSON, XML)\n\n'
                    'Understanding REST APIs is essential for modern web development, as they '
                    'serve as the backbone for communication between frontend and backend systems.'
                ),
                'author': 'charlie',
                'category': 'Technology',
                'status': 'published',
            },
            {
                'title': 'My Upcoming Guide to CSS Grid',
                'content': (
                    'CSS Grid is a powerful layout system that allows you to create complex '
                    'web layouts with ease. In this upcoming guide, I will cover everything '
                    'from basic grid concepts to advanced techniques.\n\n'
                    'Stay tuned for the full article!'
                ),
                'author': 'alice',
                'category': 'Technology',
                'status': 'draft',
            },
        ]

        posts = []
        for data in posts_data:
            post, created = Post.objects.get_or_create(
                title=data['title'],
                defaults={
                    'content': data['content'],
                    'author': users[data['author']],
                    'category': categories[data['category']],
                    'status': data['status'],
                },
            )
            posts.append(post)
            status = 'Created' if created else 'Exists'
            self.stdout.write(f'  Post: "{data["title"]}" — {status}')

        # ── Create Comments ──
        comments_data = [
            {'post_idx': 0, 'author': 'bob', 'content': 'Great introduction to Django! Very helpful for beginners.'},
            {'post_idx': 0, 'author': 'charlie', 'content': 'I love how Django handles so many things out of the box. The ORM is especially powerful.'},
            {'post_idx': 1, 'author': 'alice', 'content': 'Jaipur is absolutely stunning! I visited last year and loved every moment.'},
            {'post_idx': 1, 'author': 'charlie', 'content': 'Adding Santorini to my list right now. Those sunsets look incredible!'},
            {'post_idx': 2, 'author': 'alice', 'content': 'Made this recipe last weekend and it turned out amazing! Thanks for sharing.'},
            {'post_idx': 2, 'author': 'bob', 'content': 'The tip about kneading time is spot on. Makes all the difference.'},
            {'post_idx': 3, 'author': 'bob', 'content': 'Decorators clicked for me after reading this. Thank you!'},
            {'post_idx': 4, 'author': 'alice', 'content': 'Meditation has been a game changer for my mornings. Highly recommend!'},
            {'post_idx': 5, 'author': 'alice', 'content': 'REST APIs are so fundamental. Great explanation of the HTTP methods.'},
            {'post_idx': 5, 'author': 'bob', 'content': 'Would love to see a follow-up on authentication in REST APIs!'},
        ]

        for data in comments_data:
            comment, created = Comment.objects.get_or_create(
                post=posts[data['post_idx']],
                author=users[data['author']],
                content=data['content'],
            )
            status = 'Created' if created else 'Exists'
            self.stdout.write(f'  Comment on "{posts[data["post_idx"]].title}" by {data["author"]} — {status}')

        self.stdout.write(self.style.SUCCESS(
            f'\nDone! Seeded {len(categories_data)} categories, '
            f'{len(users_data)} users, {len(posts_data)} posts, '
            f'{len(comments_data)} comments.'
        ))
        self.stdout.write(self.style.WARNING(
            'Login credentials: alice / bob / charlie — Password: BlogPass@123'
        ))
