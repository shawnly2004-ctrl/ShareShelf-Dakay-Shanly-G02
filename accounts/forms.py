from dataclasses import field
from os import name

from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.password_validation import validate_password
from .models import User


class AuthAccessibilityMixin:
    def full_clean(self):
        super().full_clean()
        for name, field in self.fields.items():
            bound_field = self[name]
            field.widget.attrs['aria-describedby'] = f'{bound_field.auto_id}-feedback'
            field.widget.attrs['aria-invalid'] = 'true' if bound_field.errors else 'false'


class RegisterForm(AuthAccessibilityMixin, forms.ModelForm):
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Confirm password", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'contact_number',
          'community', 'user_type', 'address_detail', 'latitude', 'longitude',
          'language_pref']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['contact_number'].widget = forms.TextInput(attrs={
            'class': 'form-control',
            'type': 'tel',
            'autocomplete': 'tel',
            'inputmode': 'numeric',
            'pattern': '[0-9]+',
            'placeholder': 'Digits only',
        })
        for name in ['first_name', 'last_name', 'email', 'community']:
            self.fields[name].required = True
        for name, field in self.fields.items():
            css = 'form-select' if isinstance(field.widget, forms.Select) else 'form-control'
            field.widget.attrs['class'] = css
            if name == 'profile_photo':
                field.widget.attrs['accept'] = 'image/*'

    def clean_email(self):
        email = self.cleaned_data['email'].lower().strip()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def clean_password1(self):
        password = self.cleaned_data.get('password1')
        validate_password(password)
        return password

    def clean(self):
        cleaned = super().clean()
        if cleaned.get('password1') and cleaned.get('password2'):
            if cleaned['password1'] != cleaned['password2']:
                self.add_error('password2', "Passwords do not match.")
        return cleaned

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        user.role = 'member'
        if commit:
            user.save()
        return user


class LoginForm(AuthAccessibilityMixin, AuthenticationForm):
    username = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={'class': 'form-control', 'autofocus': True})
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )

    error_messages = {
        'invalid_login': "Invalid email or password. Please try again.",
        'inactive': "This account is inactive.",
    }

    def clean_username(self):
        return self.cleaned_data['username'].lower().strip()


class ProfileForm(AuthAccessibilityMixin, forms.ModelForm):
    profile_photo = forms.ImageField(required=False)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'contact_number',
          'community', 'user_type', 'address_detail', 'latitude', 'longitude',
          'language_pref', 'profile_photo']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['contact_number'].widget = forms.TextInput(attrs={
            'class': 'form-control',
            'type': 'tel',
            'autocomplete': 'tel',
            'inputmode': 'numeric',
            'pattern': '[0-9]+',
            'placeholder': 'Digits only',
        })
        for name in ['first_name', 'last_name', 'email', 'community']:
            self.fields[name].required = True
        for name, field in self.fields.items():
            css = 'form-select' if isinstance(field.widget, forms.Select) else 'form-control'
            field.widget.attrs['class'] = css
            if name == 'profile_photo':
                field.widget.attrs['accept'] = 'image/*'

    def clean_email(self):
        email = self.cleaned_data['email'].lower().strip()
        # Exclude the current user, otherwise saving without changing email fails
        if User.objects.filter(email__iexact=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("Another account already uses this email.")
        return email

    def clean_profile_photo(self):
        photo = self.cleaned_data.get('profile_photo')
        if photo and hasattr(photo, 'size') and photo.size > 2 * 1024 * 1024:
            raise forms.ValidationError("Image must be 2 MB or smaller.")
        return photo