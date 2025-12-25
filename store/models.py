from django.db import models


# Create your models here.


class Promotions(models.Model):
    description = models.CharField(max_length=255)
    discount = models.FloatField()
    

class Collection(models.Model):
    title = models.CharField(max_length=255)
    featured_product = models.ForeignKey(
        'Products', on_delete=models.SET_NULL, null=True, related_name='+'
    )
    
    
class Products(models.Model):
    # sku = models.CharField(max_length=10, primary_key=True)
    title = models.CharField(max_length=255)
    slug = models.SlugField()
    description: models.TextField()
    unit_price = models.DecimalField(max_digits=6, decimal_places=2)  # 9999.99
    inventory = models.IntegerField()  # 0, 1, 2, ...
    last_update = models.DateTimeField(auto_now=True)
    collection = models.ForeignKey(Collection, on_delete=models.PROTECT)
    # Many to Many relationship
    promotions = models.ManyToManyField(Promotions)
    
    
class Customer(models.Model):

    MEMBERSHIP_BRONZE = "B"
    MEMBERSHIP_SILVER = "S"
    MEMBERSHIP_GOLD = "G"

    MEMBERSHIP_CHOICES = [
        (MEMBERSHIP_BRONZE, "Bronze"),
        (MEMBERSHIP_SILVER, "Silver"),
        (MEMBERSHIP_GOLD, "Gold"),
    ]
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    birth_date = models.DateField(null=True)
    membership = models.CharField(
        max_length=1, choices=MEMBERSHIP_CHOICES, default=MEMBERSHIP_BRONZE
    )
<<<<<<< HEAD
    
    class Meta:
        db_table = 'store_customers'
        indexs = [
            models.Index(fields=['last_name', 'first_name'])
        ]        
        
=======
     
>>>>>>> 906d05f9383b1729838352dfde8c3b78791072ec
    # no required to creadte a address field here as we will create a 
    # separate address model Django automatically will create a
    # relationship between customer and address model.


<<<<<<< HEAD
=======
class meta:
    first_name = "GiveName"
    second_name = "FamilyName"    
    

>>>>>>> 906d05f9383b1729838352dfde8c3b78791072ec
class Order(models.Model):
    Payment_Pending = "P"
    Payment_Complete = "C"
    Payment_Fail = "F"

    PAYMENT_STATUS_CHOICES = [
        (Payment_Pending, "Pending"),
        (Payment_Complete, "Complete"),
        (Payment_Fail, "Failed"),
    ]
    placed_at = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(
        max_length=1, choices=PAYMENT_STATUS_CHOICES, default=Payment_Pending
    )
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT)
    
    
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.PROTECT)
    product = models.ForeignKey(Products, on_delete=models.PROTECT)
    quantity = models.PositiveSmallIntegerField()
    unit_price = models.DecimalField(max_digits=6, decimal_places=2)


class Address(models.Model):
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    # here is one to one relationship between customer and address
    # customer = models.OneToOneField(
    #     Customer, on_delete=models.CASCADE, primary_key=True
    # one to many relationship between customer and address
    customer = models.ForeignKey(
        Customer, on_delete=models.PROTECT)
    
    
class Cart(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    
    
class CartItem(models.Model):
<<<<<<< HEAD
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
=======
    cart_name = models.ForeignKey(Cart, on_delete=models.CASCADE)
>>>>>>> 906d05f9383b1729838352dfde8c3b78791072ec
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField()



    