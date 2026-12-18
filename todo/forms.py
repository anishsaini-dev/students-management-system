from django import forms
from  .models import Task

class Taskform(forms.ModelForm):
    class Meta():
        model = Task 
        fields = ['title', 'description', 'completed'] 
        weidgets = {
            'title': forms.TextInput(attrs={'class':'formcontrole' ,'palceholder':'Input Text'}),
                'description':forms.Textarea(attrs={'class' : 'fromecontrole', 'row':3})
                    }

        
        



    