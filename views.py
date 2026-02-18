from urllib import response
import uuid
from django.contrib.auth import logout as logout
from django.http import HttpResponse
from django.shortcuts import render, redirect
from .forms import RegisterForm,BookingForm,LoginForm,PaymentForm,MobileForm
from django.contrib.auth.decorators import login_required,permission_required
from django.contrib.auth import login,authenticate
from django.contrib.auth.models import User,Group
from django.core.mail import send_mail
from django.utils import timezone
from django.contrib import messages
from django_daraja.mpesa.core import MpesaClient
from .models import Booking,Payment
#from .utils import generate_otp, send_otp_via_email  
import random



@login_required(login_url='login')
def home(request):

    return render(request, 'main/home.html')


@login_required(login_url="/login")
def book(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            user = form.save()
            email = user.email
            name = user.first_name
            _from = user.flying_from
            to = user.destination
            date = user.travel_date
            if _from == 'NRB' and to == 'MSA':
                fee = 12500
            elif _from == 'NRB' and to == 'KSM':
                fee = 10500
            elif _from == 'NRB' and to == 'ELD':
              fee = 7500
            elif _from == 'KSM' and to == 'MSA':
                fee = 25000
            elif _from == 'KSM' and to == 'NRB':
                fee = 10500
            elif _from == 'KSM' and to == 'ELD':
                fee = 5000
            elif _from == 'MSA' and to == 'NRB':
                fee =12500
            elif _from == 'MSA' and to == 'KSM':
                fee = 25,000
            elif _from == 'MSA' and to == 'ELD':
                fee = 15000
            elif _from == 'ELD' and to == 'KSM':
                fee = 5000
            elif _from == 'ELD' and to == 'NRB':
                fee = 7500
            elif _from == 'ELD' and to == 'MSA':
                fee = 15000
            else:
                fee = 0
            amount = fee
            subject = 'Booking'
            message = f'hello {name},\n You have are about to book your flight from {_from} to {to}  on {date}.\n Pay ksh {amount} to get a boarding pass'
            from_email = 'nicholasflights@gmail.com'
            recipient_list = [ email ]
            
            send_mail(subject, message, from_email, recipient_list,fail_silently=False,)
            return redirect('/add_payment_number')
           # return HttpResponse('Booked successfully.Check your email {email}')
    else:
        form = BookingForm()
        
    return render(request, 'main/booking.html', {'form': form})
    

def generate_otp():
    return str(random.randint(100000, 999999))


    
    
                
            
               
               
def sign_up(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/home')
    else:
        form = RegisterForm()

    return render(request, 'registration/sign_up.html', {"form": form})



def sign_in(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
           username = form.cleaned_data['username']
           password = form.cleaned_data['password']
           user = authenticate(username=username,password=password)  
           if user is not None:
                login(request,user)
                return redirect('/home')
        else:
               messages.error(request, 'Invalid username or password')
               return HttpResponse("Try again. <a href='/home'>Go to home page</a>")
    else:
       
        form = LoginForm() 
        return render(request, 'registration/login.html', {'form': form})
    
    
    
    
    


def logout(request):
    if request.method == 'POST':
      logout(request)
      return redirect('/login')
  
def add_payment_number(request):
    if request.method == 'POST':
        form = MobileForm(request.POST)
        if form.is_valid():
                form.save()
                return redirect('/payment')
        else:
             messages.error(request, 'Enter phone number')
    else:
        form = MobileForm()
        
    return render(request, 'main/add_payment_number.html', {"form": form})

def generate_transaction_code():
        return uuid.uuid4().hex[:12].upper()
            



def payment(request):
 cl = MpesaClient()
 if request.method == 'POST':
      form = PaymentForm(request.POST)
      if form.is_valid():
          mobile_number = form.cleaned_data['mobile_number']
          email= form.cleaned_data['email']
          payment = Payment.objects.get(mobile_number= mobile_number)
          passenger = Booking.objects.get(email= email)
          _from = passenger.flying_from
          to = passenger.destination
          number = payment.mobile_number
          _email = passenger.email
          name = passenger.first_name
          otp = generate_otp()
          date = passenger.travel_date
          if _from == 'NRB' and to == 'MSA':
                fee = 12500
          elif _from == 'NRB' and to == 'KSM':
                fee = 10500
          elif _from == 'NRB' and to == 'ELD':
              fee = 7500
          elif _from == 'KSM' and to == 'MSA':
                fee = 25000
          elif _from == 'KSM' and to == 'NRB':
                fee = 10500
          elif _from == 'KSM' and to == 'ELD':
                fee = 5000
          elif _from == 'MSA' and to == 'NRB':
                fee =12500
          elif _from == 'MSA' and to == 'KSM':
                fee = 25,000
          elif _from == 'MSA' and to == 'ELD':
                fee = 15000
          elif _from == 'ELD' and to == 'KSM':
                fee = 5000
          elif _from == 'ELD' and to == 'NRB':
                fee = 7500
          elif _from == 'ELD' and to == 'MSA':
                fee = 15000
                
          else:
              fee =0
              
             
           # Use a Safaricom phone number that you have access to, for you to be able to view the prompt.
          payment.amount =int(fee)
          phone_number = f'{number}'
          amount = payment.amount
          account_reference = 'NicolasFlights'
          transaction_desc = 'Pay To Book Your Flight'
          callback_url = 'https://2390-102-219-210-90.ngrok-free.app/express-app'
          response = cl.stk_push(phone_number, amount, account_reference, transaction_desc, callback_url)
          subject = 'Ticket Information'
          message = f'hello {name},\n Thank for deciding to fly with us.\n\n Yout ticket number is {otp} . Only valid on {date}. Use it to print your boarding pass on arrival.\n\n'
          from_email = 'nicholasflights@gmail.com'
          recipient_list = [ _email ]
            
          send_mail(subject, message, from_email, recipient_list,fail_silently=False,)
          return redirect('/home')
      else:
           messages.error(request, 'Enter phone number')
 else:
    form = PaymentForm()
 return render(request, 'main/payment.html',{'form':form})
 #return redirect('/confirmation')

        
def stk_push_callback(request):
        data = request.body