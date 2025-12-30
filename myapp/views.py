from django.shortcuts import render,redirect,get_object_or_404
from myapp.models import  Man,Machine,MachineUsage,Method,Material,Shift
from django.contrib.auth.decorators import login_required
from .forms import MethodForm, AssignMachineForm,ManForm,MaterialForm,MachineUsageForm,MachineForm,ShiftForm
from rest_framework import viewsets
from myapp.serializers import ShiftSerializer, MethodSerializer, MachineSerializer, ManSerializer
def home(request):
    return render(request,"home.html")

@login_required
def create_method(request):
    if request.method == 'POST':
        form = MethodForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('method_list')
    else:
        form = MethodForm()

    return render(request, 'methodcreate.html', {'form': form})
@login_required
def method_list(request):
    methods = Method.objects.all()
    return render(request, 'methodslist.html', {'methods': methods})
def login(request):
    return render(request,"registration/login.html")
@login_required
def man_list(request):
    men=Man.objects.all()
    return render(request, 'man_list.html', {'men': men})

def man_create(request):
    form = ManForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('man_list')
    return render(request, 'man.html', {'form': form})

@login_required
def man_update(request, id):
    man = get_object_or_404(Man, id=id)
    form = ManForm(request.POST or None, instance=man)
    if form.is_valid():
        form.save()
        return redirect('man_list')
    return render(request, 'man.html', {'form': form})


def man_delete(request, id):
    man = get_object_or_404(Man, id=id)
    if request.method == 'POST':
        man.delete()
        return redirect('man_list')
    return render(request, 'mand_delete.html', {'man': man})




def machine_list(request):
    return render(request, 'machine/list.html', {'machines': Machine.objects.all()})
@login_required
def machine_create(request):
    form = MachineForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('machine_list')
    return render(request, 'machine/form.html', {'form': form})

@login_required
def machine_update(request, id):
    machine = get_object_or_404(Machine, id=id)
    form = MachineForm(request.POST or None, instance=machine)
    if form.is_valid():
        form.save()
        return redirect('machine_list')
    return render(request, 'machine/form.html', {'form': form})


def machine_delete(request, id):
    machine = get_object_or_404(Machine, id=id)
    if request.method == 'POST':
        machine.delete()
        return redirect('machine_list')
    return render(request, 'machine/delete.html', {'machine': machine})

def material_list(request):
    return render(request, 'material/list.html', {'materials': Material.objects.all()})

@login_required
def material_create(request):
    form = MaterialForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('material_list')
    return render(request, 'material/form.html', {'form': form})

@login_required
def material_update(request, id):
    material = get_object_or_404(Material, id=id)
    form = MaterialForm(request.POST or None, instance=material)
    if form.is_valid():
        form.save()
        return redirect('material_list')
    return render(request, 'material/form.html', {'form': form})


def material_delete(request, id):
    material = get_object_or_404(Material, id=id)
    if request.method == 'POST':
        material.delete()
        return redirect('material_list')
    return render(request, 'material/delete.html', {'material': material})

def method_list(request):
    return render(request, 'method/list.html', {'methods': Method.objects.all()})

@login_required
def method_create(request):
    form = MethodForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('method_list')
    return render(request, 'method/form.html', {'form': form})

@login_required
def method_update(request, id):
    method = get_object_or_404(Method, id=id)
    form = MethodForm(request.POST or None, instance=method)
    if form.is_valid():
        form.save()
        return redirect('method_list')
    return render(request, 'method/form.html', {'form': form})


def method_delete(request, id):
    method = get_object_or_404(Method, id=id)
    if request.method == 'POST':
        method.delete()
        return redirect('method_list')
    return render(request, 'method/delete.html', {'method': method})

def shift_list(request):
    shifts = Shift.objects.all()
    return render(request, 'shift/list.html', {'shifts': shifts})

@login_required
def shift_create(request):
    form = ShiftForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('shift_list')
    return render(request, 'shift/form.html', {'form': form})

@login_required
def shift_update(request, id):
    shift = get_object_or_404(Shift, id=id)
    form = ShiftForm(request.POST or None, instance=shift)
    if form.is_valid():
        form.save()
        return redirect('shift_list')
    return render(request, 'shift/form.html', {'form': form})


def shift_delete(request, id):
    shift = get_object_or_404(Shift, id=id)
    if request.method == 'POST':
        shift.delete()
        return redirect('shift_list')
    return render(request, 'shift/delete.html', {'shift': shift})


class ShiftViewSet(viewsets.ModelViewSet):
    queryset = Shift.objects.all()
    serializer_class = ShiftSerializer

class MethodViewSet(viewsets.ModelViewSet):
    queryset = Method.objects.all()
    serializer_class = MethodSerializer

class MachineViewSet(viewsets.ModelViewSet):
    queryset = Machine.objects.all()
    serializer_class = MachineSerializer

class ManViewSet(viewsets.ModelViewSet):
    queryset = Man.objects.all()
    serializer_class = ManSerializer