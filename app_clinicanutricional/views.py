from django.shortcuts import render, redirect, get_object_or_404
from .models import Nutriologo, Paciente


# Página de inicio
def inicio_clinicanutricional(request):
    return render(request, 'inicio.html')

# Agregar nutriólogo
def agregar_nutriologo(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        correo = request.POST.get('correo')
        direccion = request.POST.get('direccion')
        telefono = request.POST.get('telefono')
        experiencia = request.POST.get('experiencia')
        especialidad = request.POST.get('especialidad')

        nuevo = Nutriologo(
            nombre=nombre,
            apellido=apellido,
            correo=correo,
            direccion=direccion,
            telefono=telefono,
            experiencia=experiencia,
            especialidad=especialidad
        )
        nuevo.save()
        return redirect('ver_nutriologos')

    return render(request, 'nutriologos/agregar_nutriologo.html')

# Ver nutriólogos
def ver_nutriologos(request):
    nutris = Nutriologo.objects.all()
    return render(request, 'nutriologos/ver_nutriologos.html', {'nutris': nutris})

# Actualizar nutriólogo (formulario de edición)
def actualizar_nutriologo(request, id):
    nutri = get_object_or_404(Nutriologo, pk=id)
    return render(request, 'nutriologos/actualizar_nutriologo.html', {'nutri': nutri})

# Realizar actualización
def realizar_actualizacion_nutriologo(request, id):
    nutri = get_object_or_404(Nutriologo, pk=id)
    if request.method == 'POST':
        nutri.nombre = request.POST.get('nombre')
        nutri.apellido = request.POST.get('apellido')
        nutri.correo = request.POST.get('correo')
        nutri.direccion = request.POST.get('direccion')
        nutri.telefono = request.POST.get('telefono')
        nutri.experiencia = request.POST.get('experiencia')
        nutri.especialidad = request.POST.get('especialidad')
        nutri.save()
        return redirect('ver_nutriologos')
    return redirect('ver_nutriologos')

# Borrar nutriólogo
def borrar_nutriologo(request, id):
    nutri = get_object_or_404(Nutriologo, pk=id)
    if request.method == 'POST':
        nutri.delete()
        return redirect('ver_nutriologos')
    return render(request, 'nutriologos/borrar_nutriologo.html', {'nutri': nutri})


# Agregar paciente (muestra formulario y guarda)
def agregar_paciente(request):
    nutriologos = Nutriologo.objects.all()
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        telefono = request.POST.get('telefono')
        fechnacimiento = request.POST.get('fechnacimiento')  # formato YYYY-MM-DD
        correo = request.POST.get('correo')
        direccion = request.POST.get('direccion')
        sexo = request.POST.get('sexo')
        id_nut = request.POST.get('id_nut') or None

        nuevo = Paciente(
            nombre=nombre,
            apellido=apellido,
            telefono=telefono,
            fechnacimiento=fechnacimiento,
            correo=correo,
            direccion=direccion,
            sexo=sexo,
            id_nut_id=id_nut if id_nut else None
        )
        nuevo.save()
        return redirect('ver_pacientes')

    return render(request, 'pacientes/agregar_pacientes.html', {'nutriologos': nutriologos})


# Mostrar lista de pacientes
def ver_pacientes(request):
    pacientes = Paciente.objects.all()
    return render(request, 'pacientes/ver_pacientes.html', {'pacientes': pacientes})


# Mostrar formulario para actualizar
def actualizar_paciente(request, id):
    paciente = get_object_or_404(Paciente, id=id)
    nutriologos = Nutriologo.objects.all()
    return render(request, 'pacientes/actualizar_pacientes.html', {'paciente': paciente, 'nutriologos': nutriologos})


# Recibir POST y realizar actualización
def realizar_actualizacion_paciente(request, id):
    paciente = get_object_or_404(Paciente, id=id)
    if request.method == 'POST':
        paciente.nombre = request.POST.get('nombre')
        paciente.apellido = request.POST.get('apellido')
        paciente.telefono = request.POST.get('telefono')
        paciente.fechnacimiento = request.POST.get('fechnacimiento')
        paciente.correo = request.POST.get('correo')
        paciente.direccion = request.POST.get('direccion')
        paciente.sexo = request.POST.get('sexo')
        id_nut = request.POST.get('id_nut') or None
        paciente.id_nut_id = id_nut if id_nut else None
        paciente.save()
        return redirect('ver_pacientes')
    return redirect('ver_pacientes')


# Borrar paciente (confirmación GET, borrado en POST)
def borrar_paciente(request, id):
    paciente = get_object_or_404(Paciente, id=id)
    if request.method == 'POST':
        paciente.delete()
        return redirect('ver_pacientes')
    return render(request, 'pacientes/borrar_pacientes.html', {'paciente': paciente})