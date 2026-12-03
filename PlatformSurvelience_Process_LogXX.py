import psutil  #sysinternal suite = tool procmon
import sys
import os
import time
import schedule

def ProcessScan():
    listprocess = []


    for proc in psutil.process_iter():    #itrates running process
        info = proc.as_dict(attrs = ("pid","name","username","status"))
        info["cpu_percent"] = proc.cpu_percent(None)
        info["memory_percent"] = proc.memory_percent()

        listprocess.append(info)

    return listprocess
       

def PlatformSurvelience(FolderName):
    Border = "-" * 50
    print(Border)

    Ret = False 

    Ret = os.path.exists(FolderName)

    if (Ret == True):
        Ret = os.path.isdir(FolderName)
        if(Ret ==False):
            print("Enable to proceed as directory name is exsting but its not a directory")
    else:
        os.mkdir(FolderName)
        print("Directory for the log file gets ccreated sucessessfully")

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")

    FileName = os.path.join(FolderName,"Marvellous_%s.log" %timestamp) # file folder la janar

    fobj = open(FileName,"w")

    print(f"Log File gets created sucessfully created with name {FileName}")

    fobj.write(Border+"\n")
    fobj.write("-----Marvellous Platform Survellience System-----\n")
    fobj.write("Log file gets created at : "+timestamp+"\n")
    fobj.write(Border+"\n\n")

    fobj.write("---------------System Report------------------\n")

    # CPU Information
    fobj.write("Number of active CPU cores : %s\n" %psutil.cpu_count())
    fobj.write("CPU Usage : %s %%\n" %psutil.cpu_percent())
    fobj.write(Border+"\n")

    # RAM Information
    memory = psutil.virtual_memory()
    fobj.write("RAM Usage : %s %%\n" %memory.percent)
    fobj.write("Total RAM available  : %s \n" %memory.total)
    fobj.write(Border+"\n")

    # Network Usage
    netobj = psutil.net_io_counters()

    fobj.write("Network Usage Report\n")
    fobj.write("Sent : %.2f MB\n" %(netobj.bytes_sent / (1024 * 1024)))
    fobj.write("Recive : %.2f MB\n" %(netobj.bytes_recv / (1024 * 1024)))
    fobj.write(Border+"\n")

    # Process Log
    Data = ProcessScan()

    for info in Data:
       
        fobj.write("PID : %s\n" %info.get("pid"))
        fobj.write("Name : %s\n" %info.get("name"))
        fobj.write("User Name : %s\n" %info.get("username"))
        fobj.write("Status : %s\n" %info.get("status"))
        fobj.write("CPU Usage : %.2f\n" %info.get("cpu_percent"))
        fobj.write("RAM Usage : %.2f\n" %info.get("memory_percent"))
        fobj.write(Border+"\n")
        
    fobj.write(Border+"\n")
    fobj.write("-------------End of Log File-------------------\n")
    fobj.write(Border+"\n")

    fobj.close()



def main():
    Border = "-" * 50
    print(Border)
    print("-----Marvellous Platform Survellience System-----")
    print(Border)


    #--h --u handling
    if(len(sys.argv) == 2):

        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This Automation Script is use to perform")
            print("1: It fetch the information of running processes")
            print("2: It fetch the information about the primary storage  as RAM ")
            print("3: It fetch the information about the secondary storage as HDD ")
            print("4: It fetch the information about the microprocessor ")
            print("5: It gets auto schedule periodically")
            print("6: It maintains all record into log file")
            print("7: It sends the log files through periodically")

        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Use the Automation Script as :")
            print(f"python {sys.argv[0]} Time_Interval Folder_Name")
            print("Time_Interval : Time in minutes for periodic execution ")
            print("Folder_Name : Name of the folder for the log file creation")
            
        else:
            print("Unable to proceed as there is no matching argunment")
            print("please use --h or --u flag for getting more details")
            

    # Actual project Code
    elif(len(sys.argv) == 3):
      #print("CPU Usage : ",psutil.cpu_percent())
      print("Schedular Started Sucessfully")
      print("Press Ctrl+c to abort the automation script")

      schedule.every(int(sys.argv[1])).minutes.do(PlatformSurvelience,sys.argv[2])

      while True:
          schedule .run_pending()
          time.sleep(1)

    else:
        print("Invalid numbers of arguments")
        print("Unable to process as arguments are not matching")
        print("please use --h or --u flag for getting more details")




    print(Border)
    print("-----Thankyou For Using Our Automation System-----")
    print(Border)
    print("-----Marvellous Platform Survellience System-----")
    print(Border)

if __name__ == "__main__":
    main()