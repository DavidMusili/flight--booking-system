from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth.models import User
from .models import Booking,Payment



class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1"]
        
class LoginForm(AuthenticationForm):
    
    class Meta:
         model = User
         fields = ["username", "password"]
         
         

class BookingForm(forms.ModelForm):
    
    class Meta:
        model = Booking
        fields = ["first_name", "last_name","email","flight_type","flying_from", "destination","travel_date"]
        
        widgets = {
            'travel_date': forms.DateInput(attrs={'type': 'date'}),
        }
        
        
        
class MobileForm(forms.ModelForm):
    
    class Meta:
        model = Payment
        fields = ["mobile_number"]
        
        
class PaymentForm(forms.Form):
    
    mobile_number = forms.CharField(max_length=15)
    email = forms.CharField(max_length=200)
