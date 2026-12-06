# def decorator_fun(func):
#     def wrapper(*args, **kwargs):
#         print("Printing name: ")
#         func(*args, **kwargs)
#         print(f"Printing finished")
#     return wrapper    
# @decorator_fun
# def is_name(name):
#     print(f"{name} is my identity.") 

# is_name(name="Sunil")

def decorator_fun(func):
    def wrapper():
        print("Printing name: ")
        func()
        print(f"Printing finished")
    return wrapper    
@decorator_fun
def is_name(name):
    print(f"{name} is my identity.") 

is_name(name="Sunil")

