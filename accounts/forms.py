from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from . models import *


class RegisterForm(UserCreationForm):
    username = forms.CharField(label = 'Full Name', widget = forms.TextInput(attrs = {'class':'form-control'}))
    email = forms.EmailField(label = 'Email', widget = forms.EmailInput(attrs = {'class':'form-control'}))
    password1 = forms.CharField(label = 'Password', widget = forms.PasswordInput(attrs = {'class':'form-control'}))
    password2 = forms.CharField(label = 'Confirm-Passowrd', widget=forms.PasswordInput(attrs = {'class':'form-control'}))
    phone = forms.CharField(label = 'Phone', widget = forms.NumberInput(attrs = {'class':'form-control'}))

    class Meta:
        model =  User
        fields = ['username', 'email', 'password1', 'password2', 'phone']




class LoginForm(AuthenticationForm):
    username = forms.CharField(label = 'Email', widget = forms.EmailInput(attrs = {'class':'form-control'}))
    password = forms.CharField(label = 'Psssword', widget = forms.PasswordInput(attrs = {'class':'form-control'}))


    def clean(self):
        email = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        try:
            user = User.objects.get(email = email)
            self.cleaned_data['username'] = user.username

        except User.DoesNotExist:
            raise forms.ValidationError("Email And Password IS Incorrect")
        
        return super().clean()
    



class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('bio', 'avatar')

        widgets = {
            'bio':forms.Textarea(attrs = {'class':'form-control'}),
            'avatar':forms.FileInput(attrs = {'class':'form-input-file'})
        }