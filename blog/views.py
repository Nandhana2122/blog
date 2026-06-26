from django.shortcuts import render, redirect,get_object_or_404
from .models import Category, Product
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required

def home(request):

    categories = Category.objects.all()

    return render(
        request,
        'home.html',
        {'categories': categories}
    )


def category_products(request, category_name):

    category = get_object_or_404(
        Category,
        name=category_name
    )

    products = Product.objects.filter(
        category=category
    )

    return render(
        request,
        'products.html',
        {
            'category': category,
            'products': products
        }
    )



def category_view(request, category_name):
    products = Product.objects.filter(category__name=category_name)

    print("Category:", category_name)
    print("Products:", products)

    return render(request, 'products.html', {
        'products': products,
        'category_name': category_name
    })

def contact(request):
    return render(request, 'contact.html')

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']





def register_view(request):
    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            return render(request, 'register.html', {
                'error': 'Passwords do not match'
            })

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {
                'error': 'Username already exists'
            })

        if User.objects.filter(email=email).exists():
            return render(request, 'register.html', {
                'error': 'Email already registered'
            })

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')

    return render(request, 'register.html')



def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        print("User:", user)   # Debug

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')        


