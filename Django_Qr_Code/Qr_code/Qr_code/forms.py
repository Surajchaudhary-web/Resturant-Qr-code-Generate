from django import forms
class QrCodeForm(forms.Form):
    resturant_name = forms.CharField(
        max_length=50,
        label = "resturant name",
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Enter the resturant name'
            })
            )
    url = forms.URLField(
        max_length = 200,
        label = "url name",
        widget=forms.URLInput(attrs={
            'class':'form-control',
            'placeholder':'Enter the url name'
            }))