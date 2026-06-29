import os
import django
import requests

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'agri_sales.settings')
django.setup()

from products.models import Product
from django.core.files.base import ContentFile

product_images = {
    '有机西红柿': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20red%20organic%20tomatoes%20on%20white%20background&image_size=square',
    '大白菜': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20chinese%20cabbage%20on%20white%20background&image_size=square',
    '青椒': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20green%20bell%20pepper%20on%20white%20background&image_size=square',
    '黄瓜': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20green%20cucumber%20on%20white%20background&image_size=square',
    '胡萝卜': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20orange%20carrots%20on%20white%20background&image_size=square',
    '西兰花': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20green%20broccoli%20on%20white%20background&image_size=square',
    
    '红富士苹果': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20red%20fuji%20apples%20on%20white%20background&image_size=square',
    '新疆哈密瓜': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20hami%20melon%20cantaloupe%20on%20white%20background&image_size=square',
    '香蕉': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20yellow%20bananas%20on%20white%20background&image_size=square',
    '橙子': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20orange%20citrus%20fruits%20on%20white%20background&image_size=square',
    '草莓': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20red%20strawberries%20on%20white%20background&image_size=square',
    '葡萄': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20purple%20grapes%20on%20white%20background&image_size=square',
    
    '五常大米': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=white%20rice%20grains%20in%20bowl%20on%20white%20background&image_size=square',
    '小麦面粉': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=wheat%20flour%20in%20bag%20on%20white%20background&image_size=square',
    '花生油': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=peanut%20oil%20bottle%20on%20white%20background&image_size=square',
    '玉米糁': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=corn%20meal%20grains%20on%20white%20background&image_size=square',
    
    '土鸡蛋': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20brown%20eggs%20in%20basket%20on%20white%20background&image_size=square',
    '鸭蛋': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20duck%20eggs%20on%20white%20background&image_size=square',
    
    '五花肉': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20pork%20belly%20meat%20on%20white%20background&image_size=square',
    '牛腩': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20beef%20brisket%20meat%20on%20white%20background&image_size=square',
    '鸡胸肉': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20chicken%20breast%20meat%20on%20white%20background&image_size=square',
    '排骨': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20pork%20ribs%20on%20white%20background&image_size=square',
    
    '鲫鱼': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20carp%20fish%20on%20white%20background&image_size=square',
    '大虾': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20large%20prawns%20shrimp%20on%20white%20background&image_size=square',
    '带鱼': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20hairtail%20fish%20on%20white%20background&image_size=square',
    
    '核桃': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=walnuts%20on%20white%20background&image_size=square',
    '杏仁': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=almonds%20nuts%20on%20white%20background&image_size=square',
    '花生': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=fresh%20peanuts%20on%20white%20background&image_size=square',
    
    '生抽酱油': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=soy%20sauce%20bottle%20on%20white%20background&image_size=square',
    '陈醋': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=vinegar%20bottle%20on%20white%20background&image_size=square',
    '花椒': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=sichuan%20peppercorn%20spice%20on%20white%20background&image_size=square',
    '八角': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=star%20anise%20spice%20on%20white%20background&image_size=square',
}

def download_image(url, product_name):
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        image_name = f"{product_name.replace(' ', '_')}.jpg"
        return ContentFile(response.content, image_name)
    except Exception as e:
        print(f"下载图片失败: {product_name} - {str(e)}")
        return None

def add_images_to_products():
    for product_name, image_url in product_images.items():
        try:
            product = Product.objects.get(name=product_name)
            if not product.image:
                image_file = download_image(image_url, product_name)
                if image_file:
                    product.image.save(f"{product_name}.jpg", image_file)
                    print(f"已为 {product_name} 添加图片")
                else:
                    print(f"未能为 {product_name} 添加图片")
            else:
                print(f"{product_name} 已有图片，跳过")
        except Product.DoesNotExist:
            print(f"商品 {product_name} 不存在")

if __name__ == '__main__':
    add_images_to_products()
    print('图片添加完成！')
