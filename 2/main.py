import turtle

def koch_snowflake(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        koch_snowflake(t, order - 1, size / 3)
        t.left(60)
        koch_snowflake(t, order - 1, size / 3)
        t.right(120)
        koch_snowflake(t, order - 1, size / 3)
        t.left(60)
        koch_snowflake(t, order - 1, size / 3)
    
def main():
    order = int(input("Введіть рівень рекурсії (наприклад, від 0 до 5): "))

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-200, 100)
    t.pendown()
    
    size = 300
    
    for _ in range(3):
        koch_snowflake(t, order, size)
        t.right(120)
    
    turtle.done()

if __name__ == "__main__":
    main()

