import turtle

# Configurações iniciais
tartaruga = turtle.Turtle()

# Quadrado vermelho
tartaruga.penup()
tartaruga.goto(-200, 0)
tartaruga.pendown()
tartaruga.color("red")
for i in range(4):
    tartaruga.forward(100)
    tartaruga.right(90)

# Triângulo azul
tartaruga.penup()
tartaruga.goto(-50, 0)
tartaruga.pendown()
tartaruga.color("blue")
for i in range(3):
    tartaruga.forward(100)
    tartaruga.left(120)

# Círculo verde
tartaruga.penup()
tartaruga.goto(100, 0)
tartaruga.pendown()
tartaruga.color("green")
tartaruga.circle(50)

# Hexágono roxo
tartaruga.penup()
tartaruga.goto(200, 0)
tartaruga.pendown()
tartaruga.color("purple")
for i in range(6):
    tartaruga.forward(60)
    tartaruga.right(60)

turtle.done()
