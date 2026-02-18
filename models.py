from datetime import date
from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Destinations(models.TextChoices):
    NAIROBI = 'NRB', 'Nairobi'
    MOMBASA = 'MSA', 'Mombasa'  
    ELDORET = 'ELD', 'Eldoret'
    KISUMU = 'KSM', 'Kisumu'
    
class FlightType(models.TextChoices):
    ONE_TRIP = '1', 'One Trip'
    ROUND_TRIP = 'ROUND', 'Round trip'

class Booking(models.Model):
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    email = models.EmailField(max_length=200)
    #id_number = models.CharField(max_length=200)
    flight_type = models.CharField(max_length=200, choices = FlightType.choices,blank= True)
    flying_from = models.CharField(max_length=200, choices = Destinations.choices, blank = True)
    destination = models.CharField(max_length=200, choices = Destinations.choices, blank = True)
    travel_date = models.DateField(default=date.today)
    booked_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.first_name + ' ' + self.last_name
    
class Payment(models.Model):
    mobile_number = models.CharField(max_length=15)
    amount = models.CharField(default=0, max_length=200)
    transaction_code = models.CharField(max_length=12, editable=False)
    paid_at = models.DateTimeField(auto_now_add=True)
         
    def __str__(self):
        return self.mobile_number 
    