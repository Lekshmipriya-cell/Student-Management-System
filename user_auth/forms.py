from django import forms

class ResetPassword(forms.Form):
    new_psswd=forms.CharField(widget=forms.PasswordInput,label='Enter New Password')