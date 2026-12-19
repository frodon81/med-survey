from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, redirect
from django.contrib.auth.models import User

import string, random

import segno

from LoginAndRegister.models import InvitationCode
from LoginAndRegister.views import is_user_in_group
from Tester.models import TestResult

def generate_random_string(length = 6):
    # Создаём набор всех допустимых символов
    characters = string.ascii_letters + string.digits  # letters включает и lower, и upper case
    # Генерируем список случайных символов и соединяем в строку
    random_string = ''.join(random.choices(characters, k=length))
    return random_string

@login_required
def ValListPage(request):
    if request.user.is_authenticated:
        if is_user_in_group(request.user, 'Doctors'):
            if request.method == 'POST' and "Coll" in request.POST.keys():
                Coll = request.POST['Coll']
                if Coll == '': Coll = "0"
                Coll = int(Coll)
                codes = []
                for i in range(Coll):

                    code = generate_random_string()
                    while InvitationCode.objects.filter(code=code).exists():
                        code = generate_random_string()
                    qrcode = segno.make_qr(code).png_data_uri(scale=5)
                    codes.append([qrcode,code])
                    InvitationCode.objects.create(code = code)
                return render(request,"ValListPage.html",{"codes":codes})

@login_required
def DocPage(request):
    if request.user.is_authenticated:
        if is_user_in_group(request.user, 'Doctors'):
            users = User.objects.all()
            sortby = request.GET.get('sortby', "")



            search =request.GET.get('search')
            if search and search !="" :
                if len(search.split(" "))>1:
                    search = search.split()
                    usersS = users.filter(
                        Q(username__iregex=search[0]) | Q(email__iregex=search[0]) | Q(last_name__iregex=search[0]) | Q(
                            first_name__iregex=search[0]) | Q(id__iregex=search[0]))

                    del search[0]
                    for s in search:
                        usersS = usersS & users.filter(
                        Q(username__iregex=s) | Q(email__iregex=s) | Q(last_name__iregex=s) | Q(
                            first_name__iregex=s) | Q(id__iregex=s))
                    users = usersS
                else:
                    users = users.filter(Q(username__iregex=search) | Q(email__iregex=search) | Q(last_name__iregex = search) | Q(first_name__iregex = search) | Q(id__iregex = search))

            if sortby != "":
                users = users.order_by(sortby)

            users = users.values()
            userlist = []
            for usr in users:
                userlist.append({"id":usr["id"],
                                 "username":usr["username"],"last_name":usr["last_name"],"first_name":usr["first_name"],
                                 "last_login":usr["last_login"].strftime("%d.%m.%Y") if usr["last_login"] else "—",
                                 "date_joined":usr["date_joined"].strftime("%d.%m.%Y")})
            sorttestby = request.GET.get('sorttestby', "")
            if sorttestby != "":
                DataBase = TestResult.objects.all().order_by(sorttestby).values()
            else:
                DataBase = TestResult.objects.all().values()
            data = []
            for base in DataBase:
                user = User.objects.get(pk=base["UserID"])
                last_name = user.last_name
                first_name = user.first_name
                data.append( {"id":base["id"],
                    "UserID":base["UserID"],
                    "SName":last_name,
                    "FName":first_name,
                    "Date":base["Date"].strftime("%d.%m.%Y"),
                    "ListOfAnswer":list(map(int,base["ListOfAnswer"].split(":")[0].split())),})
            return render(request, 'DocPage.html', {"userlist":userlist,"sortby":sortby,"data":data,"sorttestby":sorttestby})
        else:
            return redirect("test")
    else:
        return redirect("login")


@login_required
def UserEdit(request):
    if request.user.is_authenticated:
        id = request.GET.get('id', "0")
        if is_user_in_group(request.user, 'Doctors'):
            if id == "0":
                return redirect("doctor")
            else:
                user = User.objects.get(pk=id)
                last_name = user.last_name
                first_name = user.first_name
                DataBase = TestResult.objects.filter(UserID = id).values()
                data = []
                for base in DataBase:

                    data.append({"id": base["id"],
                                 "Date": base["Date"].strftime("%d.%m.%Y"),
                                 "ListOfAnswer": list(map(int,base["ListOfAnswer"].split(":")[0].split())), })
                return render(request, 'UserEdit.html', {"SName":last_name,"FName":first_name,"data":data,"id":id})
        else:
            return redirect("test")
    else:
        return redirect("login")