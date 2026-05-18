from django.shortcuts import render, get_object_or_404, redirect
from .models import Country
from .forms import CountryForm

def country_list(request):
    query = request.GET.get('q', '')
    if query:
        # Пошук за континентом, як вказано в шаблоні list.html
        countries = Country.objects.filter(continent__icontains=query)
    else:
        countries = Country.objects.all()
    
    return render(request, 'list.html', {
        'countries': countries,
        'query': query
    })

def country_add(request):
    if request.method == 'POST':
        form = CountryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('country_list')
    else:
        form = CountryForm()
    return render(request, 'form.html', {'form': form, 'title': 'Додати нову країну'})

def country_edit(request, pk):
    country = get_object_or_404(Country, pk=pk)
    if request.method == 'POST':
        form = CountryForm(request.POST, instance=country)
        if form.is_valid():
            form.save()
            return redirect('country_list')
    else:
        form = CountryForm(instance=country)
    return render(request, 'form.html', {'form': form, 'title': f'Редагування: {country.name}'})

def country_delete(request, pk):
    country = get_object_or_404(Country, pk=pk)
    if request.method == 'POST':
        country.delete()
        return redirect('country_list')
    return render(request, 'confirm_delete.html', {'country': country})