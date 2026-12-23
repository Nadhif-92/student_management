from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "age", "email", "classroom"]

    def clean_age(self):
        age = self.cleaned_data["age"]

        if age < 1:
            raise forms.ValidationError(
                "Umur harus lebih dari 0."
            )

        return age

