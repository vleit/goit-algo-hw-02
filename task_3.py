def check_brackets(sequence: str) -> str:
    stack = []
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in sequence:
        #Якщо відкривальна дужка
        if char in pairs.values():
            stack.append(char)

        #Якщо закривальна дужка
        elif char in pairs:
            if not stack:
                return "Несиметрично: закривальна дужка без пари"

            top = stack.pop()
            if top != pairs[char]:
                return f"Різні типи дужок у парі: {top} та {char}"

    if stack:
        return "Несиметрично: не всі дужки закриті"

    return "Усі розділювачі симетричні"

print(check_brackets("(){}[]"))          
#Усі розділювачі симетричні

print(check_brackets("((()"))            
#Несиметрично: не всі дужки закриті

print(check_brackets("(}"))               
#Різні типи дужок у парі: ( та }

print(check_brackets("{[()(){}]}"))       
#Усі розділювачі симетричні

print(check_brackets("())"))              
#Несиметрично: закривальна дужка без пари