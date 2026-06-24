# 简易计算器
... num1 = float(input("输入第一个数字："))
... op = input("输入运算符(+ - * /)：")
... num2 = float(input("输入第二个数字："))
...
... if op == "+":
...     print("结果：", num1 + num2)
... elif op == "-":
...     print("结果：", num1 - num2)
... elif op == "*":
...     print("结果：", num1 * num2)
... elif op == "/":
...     if num2 != 0:
...         print("结果：", num1 / num2)
...     else:
...         print("除数不能为0")
... else:
...     print("无效运算符")
#计算器