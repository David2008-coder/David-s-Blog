# from django.shortcuts import render

# # Create your views here.
# def home(request):
#     return render(request, 'pages/home.html')

# def about(request):
#     return render(request, 'pages/about.html')




# from django.shortcuts import render

# def home(request):
#     # This is the lunchbox - we pack data here
#     context = {
#         'name': 'Brian',
#         'city': 'Nairobi',
#         'age': 30
#     }
#     # We send lunchbox to template
#     return render(request, 'pages/home.html', context)

# def about(request):
#     context = {
#         'name': 'Brian',
#         'bio': 'I am learning backend development with my tutor David from Nigeria'
#     }
#     return render(request, 'pages/about.html', context)

# def contact(request):
#     return render(request, 'pages/contact.html')

# def services(request):
#     return render(request, 'pages/services.html')



from django.shortcuts import render

def contact_view(request):
    # request holds everything about what user is doing
    # request.method tells us if na GET or POST

    if request.method == "POST":
        # POST means user clicked submit button and is SENDING data
        # request.POST na dictionary wey hold all form data
        name = request.POST.get('name')  # get value from input with name="name"
        email = request.POST.get('email') # get value from input with name="email"
        message = request.POST.get('message') # get value from textarea
        
        # Day 5 goal - we no get database yet, so we just print for terminal to confirm we receive am
        print(f"New Message: {name} - {email} - {message}")
        
        # Send success message to HTML so user go know say e work
        context = {
            'success': True,  # to show green success box
            'name': name  # to say Thanks {{name}}
        }
        return render(request, 'pages/contact.html', context)
    
    else:
        # GET means user just opened /contact/ page to VIEW the form. No data yet
        print("User just opened contact page with GET")
        return render(request, 'pages/contact.html')