num1 = int(input("Enter your first Number : "))
task = input("Enter + , - , * , / : ")
num2 = int(input("Enter your second Number : "))

match task : 
    case "+" : 
        print(num1 , " + ", num2 , " : " , num1+num2)
    case "-" : 
        print(num1 , " - ", num2 , " : ", num1-num2)
    case '*' :
        print(num1, " * ", num2 , " : ", num1*num2 )
    case '/' : 
        print(num1, " / " , num2 , " : " , num1/num2)
    case _ : 
        print("Enter Valid Operand")
