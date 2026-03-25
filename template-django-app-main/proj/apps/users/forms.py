from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

User = get_user_model()  # получит текущую модель пользователя (users.User)

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)  # если поле email обязательно

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        # можно добавить любые другие поля из вашей модели