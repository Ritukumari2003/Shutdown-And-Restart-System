import os

def restart():
    os.system("shutdown /r /t 1")

def restart_time():
    os.system("shutdown /r /t 20")

def shut_down():
    os.system("shutdown /r /t 1")

def log_out():
    os.system("shutdown -1")

if __name__ == '__main__':
    print(" -"*8,"Enter your Choice","- "*8)
    print(" 1.Restart the system\n 2.Restart after sometime\n 3.Shutdown the System\n 4.Logout from the system")
    ch = int(input(" Enter (1/2/3/4): "))

    if ch == 1:
        print("Proceeding with Restarting the system..")
        restart()

    elif ch == 2:
        print("Proceeding with Restarting the system in 20 seconds..")
        restart_time()

    elif ch == 3:
        print("Proceeding with Shutting down the system..")
        shut_down()

    elif ch == 4:
        print("Proceeding with Logging out from the system..")
        log_out()
    
    else:
        print("Please enter correct choice and try again!!")

