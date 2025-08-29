from django.db import models
from django.utils import timezone
from django.core.validators import RegexValidator

phone_regix = RegexValidator(regex=r'^\+998\d{9}$',
                             message='telefon raqami +9989 bilan va 9 ta raqam bilan kiriting: masalan: +998901234567')


# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class User(models.Model):
    first_name = models.CharField(max_length=100, null=False, blank=False)
    last_name = models.CharField(max_length=100, null=False, blank=False)
    phone_number = models.CharField(validators=[phone_regix], max_length=13)
    address = models.CharField(max_length=100, null=False, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Product(models.Model):

    image = models.ImageField(upload_to='image', null=True)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    title = models.CharField(max_length=100, null=False, blank=False)
    description = models.CharField(max_length=500, null=False, blank=False)
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    price = models.DecimalField(max_digits=10, decimal_places=2)


    def __str__(self):
        return f'{self.title}'



class Order(models.Model):
    STATUS_CHOICE = [
        (1, 'Yangi buyurtma'),
        (2, 'Tayyorlanmoqda'),
        (3, "Yo'lda"),
        (4, 'Buyurtma yetkazildi')
    ]
    costumer = models.ForeignKey(User, on_delete=models.CASCADE)
    address = models.CharField(max_length=500, null=False)
    status = models.IntegerField(choices=STATUS_CHOICE, default=1)
    payment_type = models.CharField(max_length=10, choices=[
        ('cash', 'Naqt pul'),
        ('card', 'Karta orqali'),
        ('online', "Online to'lov(click)")
    ])
    created_at = models.DateTimeField(auto_now_add=True)



class Order_item(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    price = models.IntegerField()
    count = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    order=models.ForeignKey(Order, null=True,on_delete=models.CASCADE)

    # def total_price(self):
    #     return self.product.price * self.count
    #
    # def __str__(self):
    #     return f"{self.count} x {self.product.name}"

#
# class Cart(models.Model):
#     costumer = models.ForeignKey(User, on_delete=models.CASCADE)
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     # price = models.ForeignKey(Product, on_delete=models.CASCADE)
#     quantity = models.PositiveIntegerField(default=1)
#     def total_price(self):
#         return self.price * self.quantity
#
#     def __str__(self):
#         return f"{self.quantity} x {self.product.name}"
