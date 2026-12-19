from pathlib import Path

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from Tester.models import TestResult

import json

TEST_DATA_PATH = Path(__file__).resolve().parent / 'test.json'

@login_required
def test(request):
    if request.user.is_authenticated:
        id = int(request.GET.get('id',"0"))
        with TEST_DATA_PATH.open(encoding="utf-8") as f:
            data = json.load(f)
        title = data[id]["title"]
        questions = data[id]["questions"]
        ColQ = len(questions)

        CompleteList = request.COOKIES.get('CompleteList', '')
        CompleteList = CompleteList.split()
        BallList = request.COOKIES.get('BallList', ' '.join(['0']*ColQ))
        BallList = BallList.split()

        if request.method == "POST":
            form = request.POST
            valid = True

            for i in range(1,ColQ+1):
                if str(i) not in form.keys():
                    valid = False
            if valid:
                CompleteList.append(id)


                ball = sum(int(form[str(i)]) for i in range(1,ColQ+1))
                BallList[id] = ball
                if id <ColQ-1:
                    id+=1

                response = redirect(f"/test?id={id}")
                response.set_cookie('CompleteList', " ".join(map(str,CompleteList)), max_age=3600, secure=True, httponly=True)
                response.set_signed_cookie("BallList", " ".join(map(str,BallList)), max_age=3600, secure=True, httponly=True)
                return response
        if sorted(set(CompleteList)) == list(map(str, range(ColQ))):
            TestResult.objects.create(UserID=request.user.id,ListOfAnswer = " ".join(map(str,BallList)))
            response = render(request, "EndTest.html")
            response.delete_cookie('CompleteList')
            response.delete_cookie('BallList')
            return response




        return render(request,"test.html",{"title":title,"quest":questions,"id":id,"CompleteList":CompleteList,"ListQ":list(map(str,range(len(questions))))})
    else:
        return redirect(f"/login")