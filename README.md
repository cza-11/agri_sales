# 农业产品销售系统 (Agri Sales)

基于 Django 6.0 的农产品在线销售平台。

## 功能特性

- 🥬 **8 大商品分类**：蔬菜、水果、粮油、肉类、蛋类、水产、坚果、调味品
- 🛒 **商品浏览**：卡片式商品展示，支持按分类筛选
- 👤 **用户系统**：注册、登录、个人信息管理
- 📦 **订单管理**：完整的购物下单流程

## 技术栈

- **后端框架**：Django 6.0.6
- **数据库**：MySQL 8.0
- **前端**：Bootstrap 5.3 + HTML/CSS
- **Python**：3.13+

## 快速开始

### 1. 克隆项目

```bash
git clone <repo-url>
cd agri_sales
```

### 2. 创建虚拟环境并安装依赖

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

### 3. 配置环境变量

复制 `.env.example` 为 `.env` 并填写你的数据库配置：

```bash
cp .env.example .env
```

修改 `.env` 中的数据库连接信息。

### 4. 初始化数据库

```bash
python manage.py migrate
python populate_data.py
```

### 5. 启动服务

```bash
python manage.py runserver
```

访问 http://127.0.0.1:8000/

## 项目结构

```
agri_sales/
├── agri_sales/          # 项目配置
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/            # 用户应用
├── products/            # 商品应用
├── orders/              # 订单应用
├── templates/           # 模板文件
├── static/              # 静态文件
├── media/               # 媒体文件（上传图片）
├── manage.py            # Django 管理入口
└── requirements.txt     # Python 依赖
```
