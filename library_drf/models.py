from django.db import models
from django.contrib.auth.models import User



class Ganre(models.Model):
    name = models.CharField(max_length=130)





class Authors(models.Model):
    full_name = models.CharField(max_length=130)
    age = models.PositiveIntegerField()




class Book(models.Model):
    VERSION = [
        ('original', 'Original'),
        ('copy', 'Copy'),
        ('translated', 'Translated')
    ]
    title = models.CharField(max_length=130)
    caption = models.TextField()
    ganre = models.ForeignKey(Ganre, on_delete=models.CASCADE, related_name='book')
    author = models.ForeignKey(Authors, on_delete=models.CASCADE, related_name='book')
    price = models.DecimalField(max_digits=8, decimal_places=2)
    version = models.CharField(max_length=130, choices=VERSION)
    created_at = models.DateTimeField(auto_now_add=True)


    def final_price(self):
        percent = {'original': 100, 'translated': 80, 'copy': 60}
        return self.price * percent[self.version] / 100



class Booking(models.Model):
    BOOKING_STATUS = [
        ('rent', 'Rent'),
        ('buy', 'Buy')
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='booking')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='booking')
    booking_status = models.CharField(max_length=130, choices=BOOKING_STATUS)
    total_price = models.DecimalField(max_digits=8, decimal_places=2)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    

