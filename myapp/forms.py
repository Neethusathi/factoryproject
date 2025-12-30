from django import forms
from myapp.models import Man,Method,Machine,Shift,MachineUsage,Material

class MethodForm(forms.ModelForm):
    class Meta:
        model = Method
        fields = ['name', 'description', 'responsible_man', 'machines', 'materials']
        widgets = {
            'machines': forms.SelectMultiple(),
            'materials': forms.SelectMultiple(),
        }
class AssignMachineForm(forms.Form):
    man = forms.ModelChoiceField(
        queryset=Man.objects.all(),
        widget=forms.Select()
    )
    machines = forms.ModelMultipleChoiceField(
        queryset=Machine.objects.all(),
        widget=forms.SelectMultiple()
    )
class ManForm(forms.ModelForm):
    class Meta:
        model = Man
        fields = '__all__'


class MachineForm(forms.ModelForm):
    class Meta:
        model = Machine
        fields = '__all__'


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = '__all__'


class ShiftForm(forms.ModelForm):
    class Meta:
        model = Shift
        fields = '__all__'


class MethodForm(forms.ModelForm):
    class Meta:
        model = Method
        fields = ['name', 'description', 'responsible_man', 'machines', 'materials']


class MachineUsageForm(forms.ModelForm):
    class Meta:
        model = MachineUsage
        fields = '__all__'
