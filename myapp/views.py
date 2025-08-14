import datetime
import json

from django.contrib import auth
from django.contrib.auth.decorators import login_required
from django.core.files.storage import FileSystemStorage
from django.db.models import Q
from django.contrib import messages
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render


from myapp.models import *

def login(request):
    return render(request,'index.html')

def login_post(request):
    uname=request.POST["textfield"]
    passw=request.POST["textfield2"]

    ob=login_table.objects.filter(username=uname,password=passw)

    if len(ob)>0:
        ob1=login_table.objects.get(username=uname,password=passw)
        request.session['lid'] = ob1.id
        if ob1.type == "admin":
            ob1=auth.authenticate(username='admin',password='admin')
            if ob1 is not None:
                auth.login(request,ob1)
            return HttpResponse("<script>alert('Login Successfully');window.location='/admin_home'</script>")

        elif ob1.type == "officer":
            ob1=auth.authenticate(username='admin',password='admin')
            if ob1 is not None:
                auth.login(request,ob1)
            return HttpResponse("<script>alert('Login Successfully');window.location='/officer_home'</script>")

        else:
            return HttpResponse("<script>alert('Invalid User')")
    else:
        return HttpResponse("<script>alert('cannot be empty')")

def logout(request):
    auth.logout(request)
    return render(request,"index.html")



@login_required(login_url='/')
def admin_home(request):
    return render(request,'adminindex.html')


@login_required(login_url='/')
def officer_home(request):
    return render(request,'officerindex.html')

@login_required(login_url='/')

def view_officer(request):
    a=officer_table.objects.all().order_by('name')
    return render(request,'manage officers.html',{'data':a})

@login_required(login_url='/')

def view_officer_search(request):
    x=request.POST["n1"]
    a=officer_table.objects.filter(name__icontains=x)
    return render(request,'manage officers.html',{'data':a})

@login_required(login_url='/')

def add_officer(request):
    return render(request,'add officer.html')
@login_required(login_url='/')

def edit_officer(request,id):
    request.session['oid']=id
    ob=officer_table.objects.get(id=id)
    return render(request,'edit officer.html',{'data':ob})

@login_required(login_url='/')

def edit_officer_post(request):
    name = request.POST["textfield"]
    place = request.POST["textfield2"]
    phone = request.POST["textfield3"]
    pin = request.POST["textfield4"]
    post = request.POST["textfield5"]

    b=officer_table.objects.get(id=request.session['oid'])


    if 'file' in request.FILES:
        image = request.FILES["file"]
        fs=FileSystemStorage()
        fp=fs.save(image.name,image)
        b.image = fp

    b.name=name
    b.phone=phone
    b.post=post
    b.place=place
    b.pin=pin
    b.save()
    return HttpResponse("<script>alert('Successfully Edited');window.location='/view_officer'</script>")
@login_required(login_url='/')

def delete_officer(request,id):
    ob=login_table.objects.get(id=id)
    ob.delete()
    return HttpResponse("<script>alert('Successfully Deleted');window.location='/view_officer'</script>")
@login_required(login_url='/')

def add_officer_post(request):
    name = request.POST["textfield"]
    place = request.POST["textfield2"]
    phone = request.POST["textfield3"]
    pin = request.POST["textfield4"]
    post = request.POST["textfield5"]
    image = request.FILES["file"]
    uname = request.POST["textfield6"]
    passw = request.POST["textfield7"]


    fs=FileSystemStorage()
    fp=fs.save(image.name,image)

    a=login_table()
    a.username=uname
    a.password=passw
    a.type='officer'
    a.save()

    b=officer_table()
    b.name=name
    b.phone=phone
    b.post=post
    b.place=place
    b.pin=pin
    b.image=fp
    b.LOGIN=a
    b.save()
    return HttpResponse("<script>alert('Successfully Added');window.location='/view_officer'</script>")

@login_required(login_url='/')

def view_complaints(request):
    a=complaint_table.objects.all()
    return render(request,'view complaint.html',{'data':a})

@login_required(login_url='/')

def view_complaints_search(request):
    y=request.POST["n2"]
    a=complaint_table.objects.filter(date__exact=y)
    return render(request,'view complaint.html',{'data':a})

@login_required(login_url='/')

def assign_work(request,id):
    request.session['rid']=id
    return render(request,'assign work.html')

@login_required(login_url='/')

# def assign_work_post(request):
#     work=request.POST["textfield"]
#     a=assign_table()
#     a.OFFICER=officer_table.objects.get(id=request.session['rid'])
#     a.date=datetime.datetime.now()
#     a.status='pending'
#     a.work=work
#     a.save()
#     return HttpResponse("<script>alert('Successfully Assigned');window.location='/view_officer'</script>")


def assign_work_post(request):
    work = request.POST["textfield"]
    officer = officer_table.objects.get(id=request.session['rid'])

    if assign_table.objects.filter(OFFICER=officer, status='pending').exists():
         return HttpResponse("<script>alert('Work already assigned to this officer.');window.location='/view_officer'</script>")
    else:
        # If no work has been assigned, proceed with assignment
        a = assign_table()
        a.OFFICER = officer
        a.CASE = case_table.objects.get(id=request.session['caseid'])
        a.date = datetime.datetime.now()
        a.status = 'pending'
        a.work = work
        a.save()
        return HttpResponse("<script>alert('Successfully Assigned');window.location='/view_officer'</script>")

@login_required(login_url='/')

def view_daily_report(request):
    a=dailyreport_table.objects.all()
    return render(request,'view daily report.html',{'data':a})

@login_required(login_url='/')

def view_daily_report_search(request):
    x=request.POST["n3"]
    a=dailyreport_table.objects.filter(date__exact=x)
    return render(request,'view daily report.html',{'data':a})
@login_required(login_url='/')

def view_feedback(request):
    a=feedback_table.objects.all()
    return render(request,'view feedback.html',{'data':a})

@login_required(login_url='/')

def view_feedback_search(request):
    y=request.POST["n4"]
    a=feedback_table.objects.filter(date__exact=y)
    return render(request,'view feedback.html',{'data':a})

@login_required(login_url='/')

def view_users(request):
    a=user_table.objects.all()
    return render(request,'view users.html',{'data':a})

@login_required(login_url='/')

def view_users_search(request):
    x=request.POST["n5"]
    a=user_table.objects.filter(name__icontains=x)
    return render(request,'view users.html',{'data':a})

@login_required(login_url='/')

def view_work(request):
    a=assign_table.objects.filter(OFFICER__LOGIN=request.session["lid"])
    return render(request,'view work and update status.html',{'data':a})

@login_required(login_url='/')

# def view_work_post(request):
#     a=assign_table.objects.all()
#     return render(request,'view work and update status.html',{'data':a})

def update_status(request,id):
    request.session['did']=id

    ob=assign_table.objects.get(id=request.session['did'])
    ob.status='completed'
    ob.date=datetime.datetime.today().now()
    ob.OFFICER=officer_table.objects.get(LOGIN__id=request.session['lid'])
    ob.save()
    return HttpResponse("<script>alert('Successfully Updated');window.location='/view_work'</script>")

@login_required(login_url='/')

def manage_daily_report(request):
    a=dailyreport_table.objects.all()
    return render(request, 'manage report.html',{'data':a})

@login_required(login_url='/')

def add_daily_report(request):
    return render(request, 'add report.html')

@login_required(login_url='/')

def add_daily_report_post(request):
    report = request.POST["textfield"]
    b=dailyreport_table()
    b.report=report
    b.date=datetime.datetime.now()
    b.OFFICER=officer_table.objects.get(LOGIN__id=request.session['lid'])
    b.save()
    return HttpResponse("<script>alert('Successfully Added');window.location='/manage_daily_report'</script>")

@login_required(login_url='/')

def edit_daily_report(request,id):
    request.session['did']=id
    ob=dailyreport_table.objects.get(id=id)
    return render(request,'edit daily report.html',{'data':ob})

@login_required(login_url='/')

def edit_daily_report_post(request):
    report = request.POST["textfield"]
    b=dailyreport_table.objects.get(id=request.session['did'])
    b.report=report
    b.date=datetime.datetime.now()
    b.OFFICER=officer_table.objects.get(LOGIN__id=request.session['lid'])
    b.save()
    return HttpResponse("<script>alert('Successfully Edited');window.location='/manage_daily_report'</script>")
@login_required(login_url='/')

def delete_daily_report(request,id):
    ob=dailyreport_table.objects.get(id=id)
    ob.delete()
    return HttpResponse("<script>alert('Successfully Deleted');window.location='/manage_daily_report'</script>")

@login_required(login_url='/')

def view_complaints_and_send_reply(request):
    a=complaint_table.objects.all()
    return render(request, 'view complaints and send reply.html',{'data':a})

@login_required(login_url='/')

def send_reply(request,id):
    request.session['cid'] = id
    return render(request, 'send reply.html')

@login_required(login_url='/')

def send_reply_post(request):
    reply=request.POST["textfield"]
    b=complaint_table.objects.get(id= request.session['cid'])
    b.reply=reply
    b.save()
    return HttpResponse("<script>alert('Successfully Send');window.location='/view_complaints'</script>")



  # k=case_table.objects.filter(USER__LOGIN__id=lid)
    kk=assign_table.objects.filter(CASE__USER__LOGIN__id=lid)
    ll=[]
    for i in kk:

        if i.OFFICER.id in ll:
            pass
        else:
            ll.append(i.OFFICER.id)
        ll.append(i.OFFICER.id)
    ob=officer_table.objects.filter(id__in=ll)
    mdata = []
    for ii in ob:
        data = {'name': ii.name, 'phone': ii.phone, 'post':ii.post, 'image':ii.image.url, 'id': ii.id,'loginid':ii.LOGIN.id}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status": "ok", "data": mdata})

@login_required(login_url='/')
def view_report(request):
    a=report_table.objects.all()
    return render(request, 'view reports.html', {'data': a})

@login_required(login_url='/')
def view_report_search(request):
    x=request.POST["n3"]
    a=report_table.objects.filter(date__exact=x)
    return render(request,'view reports.html',{'data':a})

@login_required(login_url='/')
def view_cases(request):
    a=case_table.objects.all().order_by('-riskscore')
    return render(request, 'view case.html', {'data': a})

@login_required(login_url='/')
def view_officerscaseassidn(request, id):
    request.session['caseid'] = id
    case_id = id
    officers = officer_table.objects.all()

    # Prepare a list with assignment status
    officer_data = []
    for officer in officers:
        is_assigned = assign_table.objects.filter(CASE_id=case_id, OFFICER_id=officer.id).exists()
        officer_data.append({
            'id': officer.id,
            'name': officer.name,
            'post': officer.post,
            'assigned': is_assigned
        })
    print(officer_data,'officer========')

    return render(request, 'officer assign.html', {'data': officer_data})


# def ad_assign(request,oid):
#     a = assign_table()
#     a.OFFICER = officer_table.objects.get(id=oid)
#     a.CASE = case_table.objects.get(id=request.session['caseid'])
#     a.date = datetime.datetime.now()
#     a.status = 'pending'
#     a.save()
#
#     # Successfully assigned, show an alert
#     return HttpResponse("<script>alert('Successfully Assigned');window.location='/view_officer'</script>")



@login_required(login_url='/')
def ad_assign(request, oid):
    case_id = request.session.get('caseid')

    if assign_table.objects.filter(CASE_id=case_id).exists():
        officers = officer_table.objects.all()
        officer_data = []

        for officer in officers:
            is_assigned = assign_table.objects.filter(CASE_id=case_id, OFFICER_id=officer.id).exists()
            officer_data.append({
                'id': officer.id,
                'name': officer.name,
                'post': officer.post,
                'assigned': is_assigned
            })

        # Add error message
        return render(request, 'officer assign.html', {
            'data': officer_data,
            'error': "This case has already been assigned to an officer."
        })

    # If not assigned, do the assignment
    assign_table.objects.create(
        CASE_id=case_id,
        OFFICER_id=oid,
        date=datetime.date.today(),
        status="Assigned"
    )

    # Re-render the page with success message
    officers = officer_table.objects.all()
    officer_data = []

    for officer in officers:
        is_assigned = assign_table.objects.filter(CASE_id=case_id, OFFICER_id=officer.id).exists()
        officer_data.append({
            'id': officer.id,
            'name': officer.name,
            'post': officer.post,
            'assigned': is_assigned
        })

    return render(request, 'officer assign.html', {
        'data': officer_data,
        'success': "Case successfully assigned."
    })

# @login_required(login_url='/')
# def admin_view_officer_previous_work(request,id):
#     request.session['id']=id
#     print(request.session['id'],'iddd===============')
#     aa = assign_table.objects.filter(OFFICER_id=id)
#     return render(request, 'officer previous work.html', {'assignments': aa})


@login_required(login_url='/')
def admin_view_officer_previous_work(request, id):
    request.session['id'] = id
    print(request.session['id'], 'iddd===============')
    aa = assign_table.objects.filter(OFFICER_id=id)
    return render(request, 'officer previous work.html', {'assignments': aa})



# def assign_officer(request,id):
    # p=assign_table()
    # p.CASE=case_table.objects.get(id=request.session['caseid'])
    # p.OFFICER=officer_table.objects.get(id=id)









@login_required(login_url='/')
def chatwithuser(request):
    kk= assign_table.objects.filter(OFFICER__LOGIN_id=request.session['lid'])
    print(kk,"kkkkkkkkkkkkkkkkkkkkkk")
    ll = []
    for i in kk:

        if i.CASE.USER.id in ll:
            pass
        else:
            ll.append(i.CASE.USER.id)
        ll.append(i.CASE.USER.id)
        print(ll)
    ob = user_table.objects.filter(id__in=ll)
    print(ob)
    return render(request,"fur_chat.html",{'val':ob})




def chatview(request):
    kk = assign_table.objects.filter(OFFICER__LOGIN_id=request.session['lid'])
    print(kk, "kkkkkkkkkkkkkkkkkkkkkk")
    ll = []
    for i in kk:

        if i.CASE.USER.id in ll:
            pass
        else:
            ll.append(i.CASE.USER.id)
        ll.append(i.CASE.USER.id)
        print(ll)
    ob = user_table.objects.filter(id__in=ll)
    d=[]
    for i in ob:
        r={"name":i.name,'photo':i.image.url,'loginid':i.LOGIN.id}
        d.append(r)
    return JsonResponse(d, safe=False)




def coun_insert_chat(request,msg,id):
    print("===",msg,id)
    ob=chat_table()
    ob.FROMID=login_table.objects.get(id=request.session['lid'])
    ob.TOID=login_table.objects.get(id=id)
    ob.message=msg
    ob.date=datetime.datetime.now().strftime("%Y-%m-%d")
    ob.save()

    return JsonResponse({"task":"ok"})
    # refresh messages chatlist



def coun_msg(request,id):

    ob1=chat_table.objects.filter(FROMID__id=id,TOID__id=request.session['lid'])
    ob2=chat_table.objects.filter(FROMID__id=request.session['lid'],TOID__id=id)
    combined_chat = ob1.union(ob2)
    combined_chat=combined_chat.order_by('id')
    res=[]
    for i in combined_chat:
        res.append({"from_id":i.FROMID.id,"msg":i.message,"date":i.date,"chat_id":i.id})

    obu=user_table.objects.get(LOGIN__id=id)


    return JsonResponse({"data":res,"name":obu.name,"photo":obu.image.url,"user_lid":obu.LOGIN.id})


#########################ANDROID#################################

def user_registration(request):
    name=request.POST["name"]
    phone=request.POST["phone"]
    place=request.POST["place"]
    pin=request.POST["pin"]
    image=request.FILES["image"]
    username=request.POST["username"]
    password=request.POST["password"]


    fs=FileSystemStorage()
    fp=fs.save(image.name,image)

    a=login_table()
    a.username=username
    a.password=password
    a.type='user'
    a.save()

    b=user_table()
    b.LOGIN=a
    b.name=name
    b.phone=phone
    b.place=place
    b.pin=pin
    b.image=fp
    b.save()
    return JsonResponse({'task':'valid'})

def logincode(request):
    print(request.POST)
    un = request.POST['username']
    pwd = request.POST['password']
    print(un, pwd)
    try:
        ob = login_table.objects.get(username=un, password=pwd)

        if ob is None:
            data = {"task": "invalid"}
        else:
            print("in user function")
            data = {"task": "valid", "lid": ob.id,"type":ob.type}
        r = json.dumps(data)
        print(r)
        return HttpResponse(r)
    except:
        data = {"task": "invalid"}
        r = json.dumps(data)
        print(r)
        return HttpResponse(r)




def send_feedback(request):
    comp = request.POST['feedback']
    rating=request.POST['rating']
    lid = request.POST['lid']
    lob = feedback_table()
    lob.USER = user_table.objects.get(LOGIN__id=lid)
    lob.feedback = comp
    lob.rating=rating
    lob.date = datetime.datetime.today().now()
    lob.save()
    return JsonResponse({'task': 'ok'})




def send_complaint(request):
    com = request.POST['complaint']
    lid = request.POST['lid']
    lob = complaint_table()
    lob.USER = user_table.objects.get(LOGIN__id=lid)
    lob.complaint = com
    lob.reply='pending'
    lob.date = datetime.datetime.today()
    lob.save()
    return JsonResponse({'task': 'ok'})

def view_reply(request):
    lid = request.POST['lid']
    ob=complaint_table.objects.filter(USER__LOGIN_id=lid)
    print(ob,"HHHHHHHHHHHHHHH")
    mdata=[]
    for i in ob:
        data={'complaint':i.complaint,'reply':i.reply,'date':str(i.date),'id':i.id}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status":"ok","data":mdata})

def userprofile(request):
    lid=request.POST['lid']
    ob=user_table.objects.get(LOGIN_id=lid)
    return JsonResponse({"status": "ok",
                         'name':str(ob.name),
                         'phone':str(ob.phone),
                         'place':ob.place,
                         'pin':ob.pin,
                         'image':ob.image.url[1:]
                         })


def update_profile(request):
    lid = request.POST['lid']
    name = request.POST['name']
    phone = request.POST['phone']
    place = request.POST['place']
    pin = request.POST['pin']

    try:
        ob = user_table.objects.get(LOGIN_id=lid)
        ob.name = name
        ob.phone = phone
        ob.place = place
        ob.pin = pin

        if 'image' in request.FILES:
            image_file = request.FILES['image']
            ob.image.save(image_file.name, image_file, save=True)

        ob.save()
        return JsonResponse({'status': 'ok'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)})



from .tr import predictfun
def send_case(request):
    crime_type = ["murder","rape","imitative_rape","arson","indecent_assault","kidnapping","robbery","injury","battery","drug","false_arrest_illegal_confinement","specific_economic_crimes","intimidation","larceny","extortion","breach_of_duty","fraud","gambling_crime","embezzlement","destruction_of_property","crimes_of_sexual_morals"]
    crime_type_score = [100, 75, 75, 70, 60, 60, 60, 60, 55, 50, 40, 40, 30, 30, 30, 30, 10, 10, 10, 10, 10]

    victim_gender = ['Male', 'Female', 'Unknown']
    victim_gender_score = [2.0, 2.4, 2.2]

    victim_age = ['0','1','2','3','4']
    victim_age_score = [2.5, 2, 1.5, 1.2, 1]

    victim_physical_damage = ['0', '1', '2', '3', '4', '5', '6', '7']
    victim_physical_damage_score = [0,0.5, 1, 1.2, 1.3, 1.4, 1.5, 1.6]

    victim_material_damage = ['0', '1', '2', '3', '4', '5', '6', '7']
    victim_material_damage_score = [0, 0.01, 0.02, 0.05, 0.08, 0.1, 0.15, 0.2]

    case = request.POST['case']
    lid = request.POST['lid']
    gender = victim_gender_score[victim_gender.index(request.POST['gender'])]
    age = victim_age_score[victim_age.index(request.POST['age'])]
    phy_dam = victim_physical_damage_score[victim_physical_damage.index(request.POST['physical_damage'])]
    mat_dam = victim_material_damage_score[victim_material_damage.index(request.POST['material_damage'])]
    res=predictfun(case)
    print(res)

    resscr=crime_type_score[crime_type.index(res)]

    riskscr= resscr*(gender+age)+phy_dam*(gender+age)+mat_dam*10

    print(resscr,riskscr,'-===================')
    lob = case_table()
    lob.USER = user_table.objects.get(LOGIN__id=lid)
    lob.case = case
    # lob.riskscore='0.0'
    lob.riskscore=riskscr
    lob.type=res
    # lob.type='pending'
    lob.date = datetime.datetime.today()

    # Handle file only if provided
    if 'file' in request.FILES:
        file = request.FILES['file']
        fs = FileSystemStorage()
        fp = fs.save(file.name, file)
        lob.file = fp

    lob.save()
    return JsonResponse({'task': 'ok'})










# def view_case(request):
#     lid=request.POST['lid']
#     ob = case_table.objects.filter(USER__LOGIN_id=lid)
#     mdata = []
#     for i in ob:
#         file_url = i.file.url[1:] if i.file and hasattr(i.file, 'url') else ''
#         data = {
#             'case': i.case,
#             'type': i.type,
#             'file': file_url,
#             'date': str(i.date),
#             'id': i.id,
#             'riskscore': i.riskscore
#         }
#         mdata.append(data)
#     return JsonResponse({"status": "ok", "data": mdata})


def view_case(request):
    lid = request.POST['lid']
    ob = case_table.objects.filter(USER__LOGIN_id=lid)
    mdata = []

    for i in ob:
        file_url = i.file.url[1:] if i.file and hasattr(i.file, 'url') else ''

        # Try fetching the assignment and status
        try:
            assign = assign_table.objects.get(CASE=i)
            status = assign.status
        except assign_table.DoesNotExist:
            status = "Not Assigned"

        data = {
            'case': i.case,
            'type': i.type,
            'file': file_url,
            'date': str(i.date),
            'id': i.id,
            'riskscore': i.riskscore,
            'status': status
        }
        mdata.append(data)

    return JsonResponse({"status": "ok", "data": mdata})




# def view_officers(request):
#     lid=request.POST['lid']
#
#     # k=case_table.objects.filter(USER__LOGIN__id=lid)
#     kk=assign_table.objects.filter(CASE__USER__LOGIN__id=lid)
#     ll=[]
#     for i in kk:
#
#         if i.OFFICER.id in ll:
#             pass
#         else:
#             ll.append(i.OFFICER.id)
#         ll.append(i.OFFICER.id)
#     ob=officer_table.objects.filter(id__in=ll)
#     mdata = []
#     for ii in ob:
#         data = {'name': ii.name, 'phone': ii.phone, 'post':ii.post, 'image':ii.image.url[1:], 'id': ii.id,'loginid':ii.LOGIN.id}
#         mdata.append(data)
#         print(mdata)
#     return JsonResponse({"status": "ok", "data": mdata})


def view_officers(request):
    lid = request.POST['lid']

    assigned = assign_table.objects.filter(CASE__USER__LOGIN__id=lid)
    officer_case_map = {}  # maps officer_id to a list of cases

    for assignment in assigned:
        oid = assignment.OFFICER.id
        case_desc = assignment.CASE.case

        if oid not in officer_case_map:
            officer_case_map[oid] = []
        officer_case_map[oid].append(case_desc)

    officers = officer_table.objects.filter(id__in=officer_case_map.keys())
    mdata = []
    for officer in officers:
        data = {
            'name': officer.name,
            'phone': officer.phone,
            'post': officer.post,
            'image': officer.image.url[1:],
            'id': officer.id,
            'loginid': officer.LOGIN.id,
            'cases': officer_case_map[officer.id]  # new field
        }
        mdata.append(data)

    return JsonResponse({"status": "ok", "data": mdata})



def send_report(request):
    report = request.POST['report']
    lid = request.POST['lid']
    oid = request.POST['oid']
    lob = report_table()
    lob.USER = user_table.objects.get(LOGIN__id=lid)
    lob.OFFICER = officer_table.objects.get(id=oid)
    lob.report = report
    lob.date = datetime.datetime.today()
    lob.save()
    return JsonResponse({'task': 'ok'})







def User_viewchat(request):
    fromid = request.POST["from_id"]
    toid = request.POST["to_id"]
    res = chat_table.objects.filter(Q(FROMID_id=fromid, TOID_id=toid) | Q(FROMID_id=toid, TOID_id=fromid))
    l = []

    for i in res:
        l.append({"id": i.id, "msg": i.message, "from": i.FROMID_id, "date": i.date, "to": i.TOID_id})

    return JsonResponse({"status":"ok",'data':l})


def User_sendchat(request):
    FROM_id=request.POST['from_id']
    TOID_id=request.POST['to_id']
    print(FROM_id)
    print(TOID_id)
    msg=request.POST['message']

    from  datetime import datetime
    c=chat_table()
    c.FROMID_id=FROM_id
    c.TOID_id=TOID_id
    c.message=msg
    c.date=datetime.now()
    c.save()
    return JsonResponse({'status':"ok"})