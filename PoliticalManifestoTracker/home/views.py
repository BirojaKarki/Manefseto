from django.shortcuts import render, get_object_or_404
from django.template.loader import render_to_string
from django.http import JsonResponse
from django.core.paginator import Paginator
from .models import Manifesto,Representative

from django.db.models import Q  # <-- ADD THIS
def home(request):
    manifestos = Manifesto.objects.all().order_by('-created_at')

    # Get filters
    status = request.GET.get('status')
    category = request.GET.get('category')
    search = request.GET.get('search')
    if search:
        # You mentioned "district or title", so assuming Manifesto has 'district' field
        manifestos = manifestos.filter(
            Q(title__icontains=search) | Q(representative__district__icontains=search)
        )

    if status:
        manifestos = manifestos.filter(status=status)

    if category:
        manifestos = manifestos.filter(category=category)

    
    # Check if AJAX request
    paginator = Paginator(manifestos, 5) 
    page_number = request.GET.get('page')
    manifestos = paginator.get_page(page_number)

    # 3. AJAX Response
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        html = render_to_string('home/manifesto_list.html', {'manifestos': manifestos}, request=request)
        return JsonResponse({'html': html})

    # 4. Standard Page Load
    return render(request, 'home/home.html', {
        'manifestos': manifestos
    })




def manifesto_detail(request, manifesto_id):
    manifesto = get_object_or_404(Manifesto, id=manifesto_id)
    return render(request, 'home/manifesto_detail.html', {'manifesto': manifesto})
def about_us(request):
    return render(request, 'home/about_us.html')

def legal_page(request):
    return render(request, 'home/legal.html')

from django.db.models import Q

def representative(request):
    search = request.GET.get('search')

    representatives = Representative.objects.all()

    if search:
        representatives = representatives.filter(
            Q(name__icontains=search) |
            Q(party_name__icontains=search) |
            Q(district__icontains=search) |
            Q(category__icontains=search)   # national / regional
        )

        # If user is typing -> return only cards
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return render(request, 'home/partials/representative_cards.html', {
            'representatives': representatives
        })

    # If search is empty -> return full page again
    return render(request, 'home/representative.html', {
        'representatives': representatives
    })
def rep_detail(request, id):
    # Fetch the specific rep or show a 404 error if not found
    representative = get_object_or_404(Representative, id=id)
    
    return render(request, 'home/representative_detail.html', {
        'representative': representative
    })

def location_based_view(request):
    district_name = request.GET.get('district')
    
    if district_name:
        # Filter by district
        manifestos = Manifesto.objects.filter(representative__district__icontains=district_name)
    else:
        manifestos = Manifesto.objects.all()

    # --- THE FIX STARTS HERE ---
    # If this is an AJAX request (from your JS fetch), return ONLY the results snippet
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
         return render(request, 'home/manifesto_list.html', {'manifestos': manifestos})
    # --- THE FIX ENDS HERE ---

    # If it's a normal page load (typing URL in browser), return the full page with map
    return render(request, 'home/location_based.html', {
        'manifestos': manifestos
    })

def hundred_day_plan(request):
    # Only national manifestos
    manifestos = Manifesto.objects.filter(category='National').order_by('-created_at')

    # 🔍 Get search text
    search = request.GET.get('search')

    if search:
        manifestos = manifestos.filter(
            Q(title__icontains=search) |
            Q(representative__district__icontains=search)
        )

    # Pagination
    paginator = Paginator(manifestos, 5)
    page_number = request.GET.get('page')
    manifestos = paginator.get_page(page_number)

    # AJAX response
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        html = render_to_string(
            'home/manifesto_list.html',
            {'manifestos': manifestos},
            request=request
        )
        return JsonResponse({'html': html})

    return render(request, 'home/hundred_day_plan.html', {
        'manifestos': manifestos
    })