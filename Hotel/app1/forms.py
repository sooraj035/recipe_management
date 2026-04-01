#form definition
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User



class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'password1','password2', 'first_name', 'last_name')

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)


from app1.models import Recipe
class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields ='__all__'


from app1.models import Review
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields =('rating','comment')

