"""Do'kon ombori — mahsulotlar bilan ishlaydigan konsol dastur (CRUD).

Ishga tushirish (manage.py turgan papkada, muhit yoniq holda):
    python main.py
"""
import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()  # Django'ni ishga tayyorlaydi. Modellar FAQAT shu qatordan keyin

from blog.models import Product  # noqa: E402


def read_int(prompt):
    """Butun son so'raydi; son kiritilmaguncha qayta so'rayveradi."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("  ❗ Butun son kiriting.")


def show(product):
    """Bitta mahsulotni bir qatorda chiqaradi."""
    print(
        f"  #{product.id}  {product.name}  —  {product.price} so'm,  "
        f"{product.quantity} dona, {product.is_active}",
    )


# ---------- C — Create (TAYYOR: namuna sifatida o'qib chiqing) ----------
def create_product():
    name = input("Nomi: ")
    price = read_int("Narxi (so'm): ")
    quantity = read_int("Soni: ")
    product = Product.objects.create(name=name, price=price, quantity=quantity)
    print("✅ Qo'shildi:")
    show(product)


# ---------- R — Read: hammasi (TAYYOR) ----------
def list_products():
    products = Product.objects.all()
    if not products:
        print("Hozircha mahsulot yo'q.")
        return
    print(f"Jami: {products.count()} ta")
    for product in products:
        show(product)


# ---------- R — Read: bittasi ----------


def get_product():
    product_id = read_int("Mahsulot id: ")
    product = Product.objects.filter(id=product_id).first()
    if product:
        try:
            show(Product.objects.get(id=product_id))
            return product_id
        except Exception as e:
            print(e)
    else:
        print(f"id:{product_id} yo'q")


# ---------- U — Update ----------
def update_price():
    product_id = read_int("Mahsulot id: ")
    product = Product.objects.filter(id=product_id).first()
    # 2-VAZIFA. Mahsulotni oling (yo'q bo'lsa — xabar chiqaring va return).
    #           Yangi narxni read_int() bilan so'rang, product.price ga yozing va
    #           save() qiling.
    #           Oxirida show() bilan ko'rsating.

    if product:
        price = read_int("Narxi (so'm): ")
        quantity = read_int("Soni: ")
        is_active = input("True/False: ")
        if is_active == "True" or is_active == "False":
            Product.objects.filter(id=product_id).update(
                price=price,
                quantity=quantity,
                is_active=is_active,
            )
        else:
            print("is_active da faqat True yoki False boladi")
        print("✅ O'zgardi:")
    else:
        print(f"id:{product_id} yo'q")


# ---------- D — Delete ----------
def delete_product():
    product_id = read_int("Mahsulot id: ")
    product = Product.objects.filter(id=product_id).first()
    if product:
        while True:
            delete_input = input("ha/yo'q: ").lower().strip()
            if delete_input == "ha":
                Product.objects.filter(id=product_id).delete()
                print("Product o'chirildi")
                break
            elif delete_input == "yo'q":
                print("Product o'chirilmadi")
                break
            else:
                print("faqat ha yoki yo'q kiriting")

    else:
        print(f"id:{product_id} yo'q")


# ---------- 4- va 5-VAZIFA: o'zingiz yozasiz ----------
# 4-VAZIFA. search_products() — nom bo'yicha qidirish: so'z so'rang va nomida shu so'z
#           bor mahsulotlarni chiqaring (filter + name__icontains). Menyuga 6-band
#           qilib qo'shing.

def search_products():
    name = input("nomi kiriting:")
    a = Product.objects.filter(name__icontains=name)
    for i in a.all():
        print(f"#{i.id} {i} -- {i.price} so'm, {i.quantity} dona, {i.is_active}")


# 5-VAZIFA. O'zingiz o'ylab toping va 7-band qilib qo'shing. Masalan:
#           • tugayotgan mahsulotlar: soni 5 tadan kam (quantity__lt=5);
#           • eng qimmat 3 ta mahsulot (order_by("-price")[:3]);
#           • mahsulot sonini o'zgartirish (keldi / ketdi).
def expiring_product():
    a = Product.objects.filter(quantity__lt=5)
    for i in a.all():
        print(f"#{i.id} {i} -- {i.price} so'm, {i.quantity} dona, {i.is_active}")


MENU = """
===== DO'KON OMBORI =====
1. Mahsulot qo'shish
2. Hamma mahsulotlar
3. Bitta mahsulotni ko'rish
4. Narxini o'zgartirish
5. Mahsulotni o'chirish
6. Mahsulotni nomi qidirish
7. tugayotgan mahsulotlar
0. Chiqish"""


def main():
    while True:
        print(MENU)
        choice = input("Tanlang: ").strip()
        if choice == "1":
            create_product()
        elif choice == "2":
            list_products()
        elif choice == "3":
            get_product()
        elif choice == "4":
            update_price()
        elif choice == "5":
            delete_product()
        elif choice == "6":
            search_products()
        elif choice == "7":
            expiring_product()
        elif choice == "0":
            print("Xayr!")
            break
        else:
            print("❗ Bunday band yo'q.")


if __name__ == "__main__":
    main()
