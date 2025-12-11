from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from . models import Reservation

# Create your views here.


def company(request):
    template = loader.get_template('company.html')
    return HttpResponse(template.render())



 
def viewTables(request):
    viewTables= Reservation.objects.all()
    template = loader.get_template('viewTable.html')
    context = {'viewTables' : viewTables, }
    return HttpResponse(template.render(context, request))

def bookTable(request):
    if request.method =='POST':
        user_name = request.POST["user_name"]
        email = request.POST["email"]
        starttime = int(request.POST["starttime"])
        endtime = int(request.POST["endtime"])
        resourcesid = int(request.POST["resourcesid"])

        #username shall contain no numbers
        if not user_name.isalpha():
            return HttpResponse("Enter a valid name, no intergers allowed.")

        

        #start end logic
        if(starttime >= endtime):
            print(type(user_name), type(email), type(resourcesid))
            return HttpResponse("ERRORRRR!!! Check timing")
        
        matching= Reservation.objects.filter(
            starttime=starttime,
            endtime=endtime,
            resourcesid=resourcesid,
        )
        if matching.exists():
            return HttpResponse("This exact time slot for this resource is already booked!")

        matching2 = Reservation.objects.filter(
            resourcesid=resourcesid
        )

        #get starttime in db as  a list
        dbstarttime = matching2.values_list('starttime', flat=True)
        dbstarttime = list(dbstarttime)
        
        #get endtime in db as a list

        dbendtime = matching2.values_list('endtime', flat=True)
        dbendtime = list(dbendtime)

        
        for i in range(len(dbstarttime)):
            exi_starttime = dbstarttime[i]
            exi_endtime = dbendtime[i]

            if(starttime == exi_starttime or  endtime == exi_endtime ):
                return HttpResponse("Time Slot is already booked")





        data= Reservation()

        data.user_name = user_name
        data.email = email
        data.starttime = starttime
        data.endtime = endtime
        data.resourcesid = resourcesid

        data.save()      

        message = "<h1> New Customer Created SUcessfully </h1>"


        return HttpResponse(message)    

    return render(request, "bookTable.html")




