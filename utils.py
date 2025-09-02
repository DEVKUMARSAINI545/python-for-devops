import os
import datetime

# print(os.system('df -h'))
# print(os.system(' uptime '))
# print(os.system('systeminfo'))
# print(os.system('sysctl hw.memsize'))
# print(os.system('date'))


# if you want to write the function in python look at here.
# command = 'df -h'
# def checkCPU(command):
#     return os.system(command)
# def checkCPU(command):
#     print(os.system(command))

# checkCPU(command)




def show_date():
    return datetime.datetime.today()

print(show_date())