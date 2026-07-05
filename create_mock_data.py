import os
import sys
import django
from django.core.files import File
from decimal import Decimal

# Set up Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from shop.models import Category, Product
from django.core.files.base import ContentFile
from PIL import Image, ImageDraw

def create_gradient_image(color1, color2, filename, text):
    # Create a nice gradient image using Pillow
    width, height = 600, 450
    base = Image.new('RGB', (width, height), color1)
    top = Image.new('RGB', (width, height), color2)
    mask = Image.new('L', (width, height))
    
    # Generate vertical gradient mask
    for y in range(height):
        for x in range(width):
            mask.putpixel((x, y), int(255 * (y / height)))
            
    gradient = Image.composite(top, base, mask)
    draw = ImageDraw.Draw(gradient)
    
    # Draw some abstract tech shapes
    draw.ellipse([50, 50, 200, 200], fill=None, outline=(255, 255, 255), width=2)
    draw.rectangle([400, 200, 550, 350], fill=None, outline=(255, 255, 255), width=2)
    draw.line([0, height//2, width, height//2], fill=(255, 255, 255), width=1)
    
    # Ensure media directories exist
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    gradient.save(filename, 'PNG')
    print(f"Изображение сохранено: {filename}")

def main():
    # 1. Create Categories
    cat1, _ = Category.objects.get_or_create(
        name="Компьютеры и гаджеты",
        slug="computers-and-gadgets",
        description="Современные девайсы и производительная техника для работы и развлечений."
    )
    
    cat2, _ = Category.objects.get_or_create(
        name="Умный дом",
        slug="smart-home",
        description="Устройства для автоматизации быта, комфорта и уюта в вашем доме."
    )
    
    print("Категории созданы.")
    
    # Base media path
    media_path = os.path.join('media', 'products')
    
    # 2. Define products data
    products_data = [
        {
            'category': cat1,
            'name': "Клавиатура CyberBoard v2",
            'slug': "cyberboard-v2",
            'description': "Ультрасовременная механическая клавиатура с настраиваемой RGB-подсветкой, смазанными свитчами Gateron Yellow и прочным алюминиевым корпусом. Идеально подходит для гейминга и длительного программирования.",
            'price': Decimal('15990.00'),
            'stock': 15,
            'color1': (15, 23, 42),       # Dark Slate
            'color2': (6, 182, 212),      # Cyber Cyan
            'img_name': 'cyberboard.png'
        },
        {
            'category': cat1,
            'name': "Наушники AudioNova ANC",
            'slug': "audionova-anc",
            'description': "Беспроводные наушники премиум-класса с гибридным активным шумоподавлением (ANC). Поддерживают кодеки высокого разрешения LDAC и aptX Adaptive, обеспечивая до 40 часов воспроизведения кристально чистого звука.",
            'price': Decimal('24990.00'),
            'stock': 8,
            'color1': (15, 23, 42),       # Dark Slate
            'color2': (139, 92, 246),     # Neon Purple
            'img_name': 'audionova.png'
        },
        {
            'category': cat2,
            'name': "Настольная лампа GlowMina Smart",
            'slug': "glowmina-smart",
            'description': "Умная светодиодная лампа с регулировкой цветовой температуры (2700K - 6500K) и яркости. Легко интегрируется с Apple HomeKit, Яндекс Алисой и Google Home для управления голосом.",
            'price': Decimal('4990.00'),
            'stock': 30,
            'color1': (30, 41, 59),       # Slate
            'color2': (244, 63, 94),      # Rose
            'img_name': 'glowmina.png'
        },
        {
            'category': cat2,
            'name': "Смарт-проектор CineView Pro 4K",
            'slug': "cineview-pro-4k",
            'description': "Портативный 4K ультракороткофокусный проектор со встроенной аудиосистемой Harman/Kardon. Яркость 2500 ANSI-люмен позволяет комфортно смотреть фильмы даже при дневном свете.",
            'price': Decimal('38990.00'),
            'stock': 5,
            'color1': (15, 23, 42),       # Dark Slate
            'color2': (234, 179, 8),      # Golden Yellow
            'img_name': 'cineview.png'
        }
    ]
    
    for p_data in products_data:
        # Create image file
        img_filename = os.path.join(media_path, p_data['img_name'])
        create_gradient_image(p_data['color1'], p_data['color2'], img_filename, p_data['name'])
        
        # Create or update product in DB
        product, created = Product.objects.get_or_create(
            slug=p_data['slug'],
            defaults={
                'category': p_data['category'],
                'name': p_data['name'],
                'description': p_data['description'],
                'price': p_data['price'],
                'stock': p_data['stock'],
                'available': True,
            }
        )
        
        # Link image relative path
        product.image = f"products/{p_data['img_name']}"
        product.save()
        
        status = "создан" if created else "обновлен"
        print(f"Товар '{product.name}' {status} в базе данных.")

if __name__ == '__main__':
    main()
