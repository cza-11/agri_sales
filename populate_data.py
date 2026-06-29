import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'agri_sales.settings')
django.setup()

from products.models import Category, Product
from accounts.models import User


def create_categories():
    categories = [
        {'name': '蔬菜', 'description': '各类新鲜蔬菜'},
        {'name': '水果', 'description': '各类新鲜水果'},
        {'name': '粮油', 'description': '米面粮油等农产品'},
        {'name': '肉类', 'description': '各类生鲜肉类'},
        {'name': '蛋类', 'description': '各类新鲜蛋类'},
        {'name': '水产', 'description': '各类水产品'},
        {'name': '坚果', 'description': '各类坚果干货'},
        {'name': '调味品', 'description': '各类调味品'},
    ]
    
    for cat_data in categories:
        Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={'description': cat_data['description']}
        )
    print('分类数据创建完成')


def create_products():
    vegetables = Category.objects.get(name='蔬菜')
    fruits = Category.objects.get(name='水果')
    grains = Category.objects.get(name='粮油')
    meats = Category.objects.get(name='肉类')
    eggs = Category.objects.get(name='蛋类')
    seafood = Category.objects.get(name='水产')
    nuts = Category.objects.get(name='坚果')
    seasonings = Category.objects.get(name='调味品')

    products = [
        {'name': '有机西红柿', 'description': '新鲜采摘，有机种植，口感酸甜', 'price': 5.99, 'stock': 200, 'category': vegetables},
        {'name': '大白菜', 'description': '山东大白菜，清脆爽口', 'price': 2.50, 'stock': 300, 'category': vegetables},
        {'name': '青椒', 'description': '新鲜青椒，辣味适中', 'price': 4.80, 'stock': 150, 'category': vegetables},
        {'name': '黄瓜', 'description': '顶花带刺，新鲜脆嫩', 'price': 3.99, 'stock': 180, 'category': vegetables},
        {'name': '胡萝卜', 'description': '农家种植，营养丰富', 'price': 2.99, 'stock': 250, 'category': vegetables},
        {'name': '西兰花', 'description': '绿色健康，富含维生素', 'price': 6.50, 'stock': 100, 'category': vegetables},
        
        {'name': '红富士苹果', 'description': '陕西红富士，脆甜多汁', 'price': 8.99, 'stock': 150, 'category': fruits},
        {'name': '新疆哈密瓜', 'description': '香甜可口，果肉细腻', 'price': 15.99, 'stock': 80, 'category': fruits},
        {'name': '香蕉', 'description': '新鲜香蕉，软糯香甜', 'price': 4.50, 'stock': 200, 'category': fruits},
        {'name': '橙子', 'description': '赣南脐橙，酸甜可口', 'price': 7.99, 'stock': 120, 'category': fruits},
        {'name': '草莓', 'description': '新鲜草莓，香甜多汁', 'price': 12.99, 'stock': 50, 'category': fruits},
        {'name': '葡萄', 'description': '巨峰葡萄，颗粒饱满', 'price': 9.99, 'stock': 100, 'category': fruits},
        
        {'name': '五常大米', 'description': '东北五常稻花香，粒粒饱满', 'price': 45.00, 'stock': 50, 'category': grains},
        {'name': '小麦面粉', 'description': '优质小麦粉，适合各类面食', 'price': 18.00, 'stock': 80, 'category': grains},
        {'name': '花生油', 'description': '纯物理压榨，香浓纯正', 'price': 68.00, 'stock': 40, 'category': grains},
        {'name': '玉米糁', 'description': '农家玉米糁，营养健康', 'price': 12.00, 'stock': 60, 'category': grains},
        
        {'name': '土鸡蛋', 'description': '散养土鸡蛋，蛋黄饱满', 'price': 25.00, 'stock': 100, 'category': eggs},
        {'name': '鸭蛋', 'description': '新鲜鸭蛋，营养丰富', 'price': 18.00, 'stock': 80, 'category': eggs},
        
        {'name': '五花肉', 'description': '新鲜猪肉，肥瘦相间', 'price': 28.00, 'stock': 60, 'category': meats},
        {'name': '牛腩', 'description': '精选牛腩，肉质鲜嫩', 'price': 45.00, 'stock': 40, 'category': meats},
        {'name': '鸡胸肉', 'description': '新鲜鸡胸肉，低脂健康', 'price': 19.99, 'stock': 70, 'category': meats},
        {'name': '排骨', 'description': '新鲜排骨，肉质鲜美', 'price': 32.00, 'stock': 50, 'category': meats},
        
        {'name': '鲫鱼', 'description': '鲜活鲫鱼，营养丰富', 'price': 15.00, 'stock': 40, 'category': seafood},
        {'name': '大虾', 'description': '新鲜大虾，肉质饱满', 'price': 68.00, 'stock': 30, 'category': seafood},
        {'name': '带鱼', 'description': '新鲜带鱼，肉质细嫩', 'price': 25.00, 'stock': 50, 'category': seafood},
        
        {'name': '核桃', 'description': '薄皮核桃，营养丰富', 'price': 35.00, 'stock': 60, 'category': nuts},
        {'name': '杏仁', 'description': '原味杏仁，健康零食', 'price': 42.00, 'stock': 40, 'category': nuts},
        {'name': '花生', 'description': '新鲜花生，香脆可口', 'price': 18.00, 'stock': 80, 'category': nuts},
        
        {'name': '生抽酱油', 'description': '酿造酱油，味道鲜美', 'price': 15.00, 'stock': 100, 'category': seasonings},
        {'name': '陈醋', 'description': '山西陈醋，风味独特', 'price': 12.00, 'stock': 80, 'category': seasonings},
        {'name': '花椒', 'description': '四川花椒，麻香浓郁', 'price': 35.00, 'stock': 30, 'category': seasonings},
        {'name': '八角', 'description': '广西八角，香气扑鼻', 'price': 28.00, 'stock': 40, 'category': seasonings},
    ]

    for prod_data in products:
        Product.objects.get_or_create(
            name=prod_data['name'],
            defaults={
                'description': prod_data['description'],
                'price': prod_data['price'],
                'stock': prod_data['stock'],
                'category': prod_data['category'],
                'is_active': True
            }
        )
    print('商品数据创建完成')


def create_users():
    users = [
        {'username': 'zhangsan', 'email': 'zhangsan@example.com', 'password': '123456', 'phone': '13800138001', 'address': '北京市朝阳区'},
        {'username': 'lisi', 'email': 'lisi@example.com', 'password': '123456', 'phone': '13800138002', 'address': '上海市浦东新区'},
        {'username': 'wangwu', 'email': 'wangwu@example.com', 'password': '123456', 'phone': '13800138003', 'address': '广州市天河区'},
        {'username': 'zhaoliu', 'email': 'zhaoliu@example.com', 'password': '123456', 'phone': '13800138004', 'address': '深圳市南山区'},
        {'username': 'sunqi', 'email': 'sunqi@example.com', 'password': '123456', 'phone': '13800138005', 'address': '杭州市西湖区'},
    ]

    for user_data in users:
        user, created = User.objects.get_or_create(
            username=user_data['username'],
            defaults={
                'email': user_data['email'],
                'phone': user_data['phone'],
                'address': user_data['address']
            }
        )
        if created:
            user.set_password(user_data['password'])
            user.save()
    print('用户数据创建完成')


if __name__ == '__main__':
    create_categories()
    create_products()
    create_users()
    print('所有数据填充完成！')
