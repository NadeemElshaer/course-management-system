from django import forms
from .models import Enrollment
from courses.models import Course

class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ['course']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # تخصيص المظهر وتنسيق الحقل بالـ Bootstrap
        self.fields['course'].widget.attrs.update({'class': 'form-select'})
        self.fields['course'].label = "اختر الكورس الجديد"