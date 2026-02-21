def calculate(request):
    if request.operation == 'add':
        return request.num1 + request.num2
    elif request.operation == 'subtract':
        return request.num1 - request.num2
    elif request.operation == 'multiply':
        return request.num1 * request.num2
    elif request.operation == 'divide':
        if request.num2 != 0:
            return request.num1 / request.num2
        else:
            raise Exception('Cannot divide by zero')
    else:
        raise Exception('Invalid operation')