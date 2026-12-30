# Variable Example
ec2_instance_name = 'Project-xyz-instance'
print(ec2_instance_name)


#Global Variable Example

a = 1
b = 2 # a and b are global variables

def addition():
    print(a+b)

def subtract():
    print(a-b)

addition()
subtract()

# Non-Global/Local Variable Example

def addition():
    a = 5
    b = 8
    print(a+b)

def subtract():
    a = 5
    b = 8
    print(a-b)

addition()
subtract()