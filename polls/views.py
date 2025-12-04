from django.shortcuts import render
from django.urls import reverse
from django.shortcuts import get_object_or_404
from django.views import generic
from . models import Question,Choice
from django.http import HttpResponseRedirect
from django.db.models import F

# Create your views here.

class IndexView(generic.ListView):
    template_name="polls/index.html"
    context_object_name = "all_question"

    def get_queryset(self):
        return Question.objects.order_by("-pub_date")[:5]



class DetailViews(generic.DetailView):
    model = Question
    context_object_name = "question"
    template_name = "polls/details.html"

def  vote(request,question_id):
    question = get_object_or_404(Question,pk=question_id)
    try:
        selected_choice= question.choice_set.get(pk=request.POST["choice"])
    except (KeyError,Choice.DoesNotExist):
        context={
            "question":question,
            "error_message":"You didn't select a choice"
        }
        return render(request,"polls/details.html",context)
    else:
        selected_choice.votes=F("votes") + 1
        selected_choice.save()
        return HttpResponseRedirect(reverse("polls:result", args=(question.id,)))



class ResultsView(generic.DetailView):
    model =Question
    template_name= "polls/result.html"
