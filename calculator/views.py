from django.shortcuts import render
import math

def home(request):

    result = None

    if request.method == "POST":

        num1 = float(request.POST.get("num1"))
        num2 = float(request.POST.get("num2") or 0)

        operation = request.POST.get("operation")

        if operation == "add":
            result = num1 + num2

        elif operation == "subtract":
            result = num1 - num2

        elif operation == "multiply":
            result = num1 * num2

        elif operation == "divide":
            if num2 != 0:
                result = num1 / num2
            else:
                result = "Cannot divide by zero"

        elif operation == "percentage":
            result = (num1 * num2) / 100

        elif operation == "square":
            result = num1 ** 2

        elif operation == "sqrt":
            if num1 >= 0:
                result = math.sqrt(num1)
            else:
                result = "Invalid number"

    return render(request, "calculator.html", {
        "result": result
    })