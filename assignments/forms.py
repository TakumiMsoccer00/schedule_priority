
from django import forms
from .models import Assignment


class AssignmentForm(forms.ModelForm):
    class Meta:
        model = Assignment
        fields = [
            "title",
            "deadline",
            "importance",
            "memo",
        ]

        labels = {
            "title": "課題名",
            "deadline": "締切日",
            "importance": "重要度",
            "memo": "メモ",
        }

        widgets = {
            "deadline": forms.DateInput(
                attrs={"type": "date"}
            ),
            "memo": forms.Textarea(
                attrs={"rows": 4}
            ),
        }
