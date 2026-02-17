from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile
from django.utils.translation import gettext_lazy as _

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(label=_('Email Address'))

    class Meta:
        model = User
        fields = ['username', 'email']
        labels = {
            'username': _('Username'),
        }

class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField(label=_('Email Address'))

    class Meta:
        model = User
        fields = ['username', 'email']
        labels = {
            'username': _('Username'),
        }

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['image', 'bio']
        labels = {
            'image': _('Profile Picture'),
            'bio': _('Bio Information'),
        }
