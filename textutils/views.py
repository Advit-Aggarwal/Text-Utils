# I have creted this file - Advit 
from django.http import HttpResponse
from django.shortcuts import render
def index(request):
    return render(request, 'index.html')
def analyse(request):
    # Get the text
    djtext = request.POST.get('text', 'default')
    # checkbox value
    removepunc = request.POST.get('removepunc', 'off')
    fullcaps = request.POST.get('fullcaps', 'off')
    newlineremove = request.POST.get('newlineremove', 'off')
    spaceremove = request.POST.get('spaceremove', 'off')
    charcount = request.POST.get('charcount', 'off')
    purp = ""
    analyzed = ""
    number = 0
    if removepunc == "on":
        number += 1
    if fullcaps == "on":
        number += 1
    if newlineremove == "on":
        number += 1
    if spaceremove == "on":
        number += 1
    if charcount == "on":
        number += 1
    
    if number > 0:
        if removepunc == "on":
            number -= 1
            punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
            for char in djtext:
                if char not in punctuations:
                    analyzed = analyzed + char
            
            purp = purp + "Removed Punctuations"
            
        if fullcaps == "on":
            number -= 1
            if analyzed != "":
                djtext = analyzed
                if number > 0:
                    purp = purp + ", "
                else:
                    purp = purp + " and "
                analyzed = ""
            for char in djtext:
                analyzed = analyzed + char.upper()
            
            purp = purp + "Changed to Uppercase"
        if newlineremove == "on":
            number -= 1
            if analyzed != "":
                djtext = analyzed
                if number > 0:
                    purp = purp + ", "
                else:
                    purp = purp + " and "
                analyzed = ""
                
            for char in djtext:
                if char != "\n" and char != "\r":
                    analyzed = analyzed + char
            
            purp = purp + "Removed New Lines"
        if spaceremove == "on":
            number -= 1
            if analyzed != "":
                djtext = analyzed
                if number > 0:
                    purp = purp + ", "
                else:
                    purp = purp + " and "
                analyzed = ""
            for index, char in enumerate(djtext):
                if not(djtext[index] == " " and djtext[index+1] == " "):
                    analyzed = analyzed + char
            
            purp = purp + "Removed Extra Spaces"
            
        if charcount == "on":
            number -= 1
            if analyzed != "":
                djtext = analyzed
                if number > 0:
                    purp = purp + ", "
                else:
                    purp = purp + " and "
            count = 0
            for char in djtext:
                if char != " ":
                    count = count + 1
            
            purp = purp + "Counted Characters"
            analyzed += '<br>' +  "Total Characters (excluding spaces) are : " + str(count)
    else:
        return HttpResponse("Give some input and select any operation to perform")
    
    params = {'analysed_text': analyzed, 'purpose': purp}
    return render(request, 'analyse.html', params)