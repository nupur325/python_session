import threading
import time
def report(name):
    for i in range(3):
        print(name,i)
        time.sleep(1)

        #Thread creates a thread.
t1 = threading.Thread(target=report,args=("Student",)) #args is a tuple
t2 = threading.Thread(target=report,args=("result",))

t1.start() #begins execution
t2.start()
t1.join() #waits for thread to finish
t2.join()
print("Process complete")