from django import forms
from .models import Login

class LoginForm(forms.ModelForm):
    
    # name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'placeholder': 'Enter your name'}))
    # email = forms.EmailField(max_length=100, widget=forms.EmailInput(attrs={'placeholder': 'Enter your email'}))
    # password = forms.CharField(max_length=100, widget=forms.PasswordInput())
    
    class Meta:
        model = Login
        fields = '__all__'
        widgets = {
            'password': forms.PasswordInput(),
            'name': forms.TextInput(attrs={'placeholder': 'Enter your name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your email'})
        }