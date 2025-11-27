# Shows welcome screen and lets user pick a profile to load from all available json files in current folder.
import os
import tkinter as tk
from Menu import Menu
from datetime import datetime
#print(os.path.abspath(os.getcwd()))
myFiles = []
myDates = []

# Loads all files with extension stf into the list myFiles with the most recent as the first element.
# myFiles has the filename followed by the human-readable last-edited date listed. Needs to be split by '?'.
for x in os.listdir():
    if x.endswith(".stf"):
        if len(myFiles) == 0:
            myFiles.append(x + "?" + datetime.fromtimestamp(os.path.getmtime(x)).strftime('%Y-%m-%d %H:%M:%S'))
            myDates.append(os.path.getmtime(x))
        else:
            for i in range(0,len(myFiles)):
                if os.path.getmtime(x) > myDates[i]:
                    myFiles.insert(0,x + "?" + datetime.fromtimestamp(os.path.getmtime(x)).strftime('%Y-%m-%d %H:%M:%S'))
                    myDates.insert(0,os.path.getmtime(x))
                else:
                    if len(myFiles) - 1 == i:
                        myFiles.append(
                            x + "?" + datetime.fromtimestamp(os.path.getmtime(x)).strftime('%Y-%m-%d %H:%M:%S'))
                        myDates.append(os.path.getmtime(x))
        #print(x)
        #print(os.path.getctime(x))
        #print(datetime.fromtimestamp(os.path.getctime(x)).strftime('%Y-%m-%d %H:%M:%S'))
#print(myFiles)
window = tk.Tk()
window.title("Welcome to Stashflow")

window.geometry("400x400+"+ str(int(window.winfo_screenwidth()/2)-200)+'+'+ str(int(window.winfo_screenheight()/2)-200))
m = Menu(window, None)
m.welcomeMenu(myFiles)
window.mainloop()