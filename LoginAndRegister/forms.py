from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class CustomUserCreationForm(UserCreationForm):
    # Переопределяем поля с русскими подписями и сообщениями
    username = forms.CharField(
        max_length=150,
        required=True,
        label='Имя пользователя',
        help_text='Обязательное поле. Не более 150 символов. Только буквы, цифры и символы @/./+/-/_ .',
        error_messages={
            'required': 'Имя пользователя обязательно для заполнения.',
            'unique': 'Пользователь с таким именем уже существует.',
            'invalid': 'Введите корректное имя пользователя. Оно может содержать только буквы, цифры и @/./+/-/_ .',
        }
    )

    first_name = forms.CharField(
        max_length=150,
        required=True,
        label='Имя',
        error_messages={'required': 'Имя обязательно для заполнения.'}
    )

    last_name = forms.CharField(
        max_length=150,
        required=True,
        label='Фамилия',
        error_messages={'required': 'Фамилия обязательна для заполнения.'}
    )

    password1 = forms.CharField(
        label='Пароль',
        strip=False,
        widget=forms.PasswordInput,
        help_text=(
            'Ваш пароль должен содержать не менее 8 символов.<br>'
            'Он не должен быть слишком простым и не должен состоять только из цифр.'
        ),
        error_messages={
            'required': 'Пароль обязателен для заполнения.',
        }
    )

    password2 = forms.CharField(
        label='Подтверждение пароля',
        strip=False,
        widget=forms.PasswordInput,
        help_text='Введите тот же пароль, что и выше, для подтверждения.',
        error_messages={
            'required': 'Подтверждение пароля обязательно.',
            'password_mismatch': 'Пароли не совпадают.',
        }
    )

    class Meta:
        model = User
        fields = ( 'first_name', 'last_name', 'username', 'password1', 'password2')