from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django import forms
from .models import Profile


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')


class ProfileForm(forms.ModelForm):
    first_name = forms.CharField(max_length=100, required=False, label='Ism')
    last_name = forms.CharField(max_length=100, required=False, label='Familiya')
    email = forms.EmailField(required=False, label='Email')

    class Meta:
        model = Profile
        fields = ('avatar', 'phone', 'address', 'bio')
        labels = {
            'avatar': 'Profil rasmi',
            'phone': 'Telefon raqam',
            'address': 'Manzil',
            'bio': 'O\'zingiz haqingizda',
        }
