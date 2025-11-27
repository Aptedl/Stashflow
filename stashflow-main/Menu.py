import sys
import tkinter as tk
import tkinter.simpledialog
import datetime

import Application
import Utility
from Profile import Profile

#data = Profile()


class Menu:
    def __init__(self, window: tk.Tk, profile):
        # Text obtained through popup window
        self.var = []
        self.popup = None
        self.invalidTextShown = True
        self.currentActivity = ""

        self.window = window
        self.buttons = []
        #self.mainMenu()
        self.profile = profile
        self.myFiles = []
        self.graphSection = None

    def welcomeMenu(self,myFiles):
        self.myFiles = myFiles
        self.loadMenu(["New", "Continue", "Open", "Quit"],
                      [self.new, self.last, self.open, self.quit])

    def mainMenu(self):
        self.loadMenu(["Income", "Expenses", "Assets", "Liabilities", "Other"],
                      [self.income, self.expenses, self.assets, self.debt, self.other])
        #self.window.attributes('-fullscreen',True)
        self.window.geometry("%dx%d+0+0" % (self.window.winfo_screenwidth(), self.window.winfo_screenheight()))
        self.window.title("**Stashflow**" + " ... You are working on file: " + self.myFiles[0].split("?")[0])
        self.graphSection = Application.GraphFuncs(self.window,self.profile)
        print(Utility.tax(80000, self.profile.provincial))
    def updateProfile(self):
        try:
            for v in self.var:
                if (v.get() == ""): raise Exception

            if(self.currentActivity == "Add Asset"):
                self.profile.addAsset(self.var)
            if(self.currentActivity == "Add Income"):
                self.profile.addIncome(self.var)
            if(self.currentActivity == "Add Expense"):
                self.profile.addExpense(self.var)
            if (self.currentActivity == "Add Debt"):
                self.profile.addLiability(self.var)
            
            value = self.var[0].get()

            if(self.currentActivity == "Remove Asset"):
                for asset in self.profile.asset:
                    if(asset.description == value):
                        self.profile.asset.remove(asset)
            if(self.currentActivity == "Remove Income"):
                for income in self.profile.income:
                    if(income.description == value):
                        self.profile.income.remove(income)
            if(self.currentActivity == "Remove Expense"):
                for expense in self.profile.expense:
                    if(expense.description == value):
                        self.profile.expense.remove(expense)
            if (self.currentActivity == "Remove Debt"):
                for debt in self.profile.liability:
                    if (debt.description == value):
                        self.profile.liability.remove(debt)

            self.clearPopup()
            self.var.clear()
            self.profile.saveToFile(self.myFiles[0].split("?")[0])
            self.graphSection.changeGraph("Next")
            self.graphSection.changeGraph("Next")

        except Exception as e:
            print(e)
            if (self.invalidTextShown):
                tk.Label(self.popup, text="Invalid Submission!").pack(side="bottom", pady=10, padx=10)
                self.invalidTextShown = False

    def clearPopup(self):
        self.popup.destroy()
        self.popup = None

    def generatePopup(self, windowTitle):
        self.popup = tk.Toplevel(self.window)
        self.popup.wm_title(windowTitle)
        self.popup.tkraise(self.window)

        self.popup.protocol('WM_DELETE_WINDOW', lambda: self.clearPopup())  # If it is closed then set it to False
        self.var.clear()

    def generateEntry(self, placeholderText, variable):
        entry1 = tk.Entry(self.popup, textvariable=variable, bd=5, width=35)
        entry1.pack(side="top", padx=40)
        entry1.insert(0, placeholderText)
        entry1.bind('<FocusIn>', lambda event: entry1.delete(0, tk.END))

        def focusOut():
            if variable.get() == "":
                entry1.insert(0, placeholderText)

        entry1.bind('<FocusOut>', lambda event: focusOut())

    def generateDateMenu(self, text):
        today = datetime.datetime.now()
        tmp = Utility.getX(self.profile)
        #year_to = tmp[len(tmp)-1] - self.profile.age
        #year_to = today.year + year_to
        year_to = tmp[len(tmp)-1]
        months = ["Jan", "Feb", "Mar",
                  "Apr", "May", "June",
                  "July", "Aug", "Sept",
                  "Oct", "Nov", "Dec"]
        days = [i for i in range(1, 31)]
        years = [i for i in range(today.year, (year_to + 1))]

        starting = len(self.var)
        self.var.append(tk.StringVar(self.popup))
        self.var.append(tk.StringVar(self.popup))
        self.var.append(tk.StringVar(self.popup))

        tk.Label(self.popup, text=text).pack(side="top", pady=10, padx=10)
        #tk.OptionMenu(self.popup, self.var[starting], *months).pack(side="top", padx=10)
        #tk.OptionMenu(self.popup, self.var[starting + 1], *days).pack(side="top", padx=10)
        tk.OptionMenu(self.popup, self.var[starting + 2], *years).pack(side="top", padx=10)

    """
    FOR THE ADD INCOME, ADD EXPENSE MENU
    """
    def addPopup1(self, windowTitle, action, activity):#activity = Mnthly Income, windowTitle = Add Monthly Income:, action = 
        if (self.popup is not None): return
        self.currentActivity = "Add " + activity
        self.generatePopup(windowTitle)
        self.var.append(tk.StringVar(self.popup))

        self.generateEntry("Name your {} source".format(activity), self.var[0])
        self.var.append(tk.StringVar(self.popup))

        self.generateEntry("Set your {} value ($)".format(activity), self.var[1])

        tk.Label(self.popup, text="Frequency").pack(side="top", pady=10, padx=10)
        frequencyOptions = ["Weekly", "Bi-Weekly", "Monthly", "Yearly"]
        self.var.append(tk.StringVar(self.popup))
        tk.OptionMenu(self.popup, self.var[len(self.var) - 1], *frequencyOptions).pack(side="top", padx=10)

        self.var.append(tk.StringVar(self.popup))
        tk.Label(self.popup, text="Is this taxable?").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[3], *["Yes", "No"]).pack(side="top", padx=10)

        self.var.append(tk.StringVar(self.popup))
        tk.Label(self.popup, text="What inflation rate affects this?").pack(side="top",pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[4], *Utility.getRates(self.profile)).pack(side="top", padx=10)

        #self.generateDateMenu("Starting Date:")
        #self.generateDateMenu("Ending Date:")
        self.var.append(tk.StringVar(self.popup))
        tk.Label(self.popup, text="Start Year").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[5], *Utility.getMilestones(self.profile)).pack(side="top", padx=10)

        self.var.append(tk.StringVar(self.popup))
        tk.Label(self.popup, text="End Year").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[6], *Utility.getMilestones(self.profile)).pack(side="top", padx=10)

        tk.Button(self.popup, text="Submit", command=action).pack(side=tk.BOTTOM, pady=20)
        self.invalidTextShown = True

    """
    FOR THE ADD ONE-TIME INCOME, ONE-TIME EXPENSE MENUS
    """
    '''
    def addPopup2(self, windowTitle, action, activity):
        if (self.popup is not None): return
        self.currentActivity = "One Time " + activity
        self.generatePopup(windowTitle)
        self.var.append(tk.StringVar(self.popup))
        self.generateEntry("Name your {} source".format(activity), self.var[0])
        self.var.append(tk.StringVar(self.popup))
        self.generateEntry("Set your {} value ($)".format(activity), self.var[1])

        tk.Button(self.popup, text="Submit", command=action).pack(side=tk.BOTTOM, pady=20)
        self.invalidTextShown = True
    '''
    """
    FOR THE REMOVE INCOME, REMOVE EXPENSE, REMOVE ASSETS MENUS
    """
    def addPopup3(self, windowTitle, text, action, OPTIONS):
        if (self.popup is not None): return
        self.currentActivity = windowTitle
        self.generatePopup(windowTitle)

        self.var.append(tk.StringVar(self.window))

        tk.Label(self.popup, text=text).pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[0], *OPTIONS).pack(side="top", padx=10)
        tk.Button(self.popup, text="Submit", command=action).pack(pady=20)
        self.invalidTextShown = True

    """
    FOR THE ADD ASSETS MENU
    """

    def addPopup4(self, windowTitle, action):
        if (self.popup is not None): return
        self.currentActivity = "Add Asset"
        self.generatePopup(windowTitle)

        for i in range(10):
            self.var.append(tk.StringVar(self.popup))

        self.generateEntry("Name your asset", self.var[0])
        self.generateEntry("Set your asset's value", self.var[1])
        self.generateEntry("1", self.var[2])

        tk.Label(self.popup, text="Are earnings taxable?").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[3], *["True", "False"]).pack(side="top", padx=10)

        tk.Label(self.popup, text="What inflation rate affects this?").pack(side="top",pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[4], *Utility.getRates(self.profile)).pack(side="top", padx=10)

        tk.Label(self.popup, text="Purchase Year").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[5], *Utility.getMilestones(self.profile)).pack(side="top", padx=10)

        tk.Label(self.popup, text="Sell Year").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[6], *Utility.getMilestones(self.profile)).pack(side="top", padx=10)

        tk.Label(self.popup, text="Interest/Growth Rate").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[7], *Utility.getRates(self.profile)).pack(side="top", padx=10)

        tk.Label(self.popup, text="Is this asset capital?").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[8], *["True", "False"]).pack(side="top", padx=10)

        tk.Label(self.popup, text="Is this RRSP?").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[9], *["True", "False"]).pack(side="top", padx=10)

        tk.Button(self.popup, text="Submit", command=action).pack(pady=20)
        self.invalidTextShown = True

    """
        FOR THE ADD Debts MENU
        """
    def addPopup6(self, windowTitle, action):
        if (self.popup is not None): return
        self.currentActivity = "Add Debt"
        self.generatePopup(windowTitle)

        for i in range(9):
            self.var.append(tk.StringVar(self.popup))

        self.generateEntry("Name your liability", self.var[0])
        self.generateEntry("Set your liability's value", self.var[1])

        tk.Label(self.popup, text="How often do you make payments?").pack(side="top", pady=10, padx=10)
        frequencyOptions = ["Weekly", "Bi-Weekly", "Monthly", "Yearly"]
        tk.OptionMenu(self.popup, self.var[2], *frequencyOptions).pack(side="top", padx=10)

        tk.Label(self.popup, text="Are earnings taxable?").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[3], *["True", "False"]).pack(side="top", padx=10)

        tk.Label(self.popup, text="What inflation rate affects this?").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[4], *Utility.getRates(self.profile)).pack(side="top", padx=10)

        tk.Label(self.popup, text="Purchase Year").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[5], *Utility.getMilestones(self.profile)).pack(side="top", padx=10)

        tk.Label(self.popup, text="Sell Year").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[6], *Utility.getMilestones(self.profile)).pack(side="top", padx=10)

        tk.Label(self.popup, text="Interest/Growth Rate").pack(side="top", pady=10, padx=10)
        tk.OptionMenu(self.popup, self.var[7], *Utility.getRates(self.profile)).pack(side="top", padx=10)

        self.generateEntry("How much are your payments?", self.var[8])

        tk.Button(self.popup, text="Submit", command=action).pack(pady=20)
        self.invalidTextShown = True

    def addPopup5(self, windowTitle, action):
        if (self.popup is not None): return
        self.generatePopup(windowTitle)

    def addIncome(self):
        self.addPopup1("Add Monthly Income:", lambda: self.updateProfile(), "Income")

    #def addOneTimeIncome(self):
    #    self.addPopup2("Add One-Time Income", lambda: self.updateProfile(), "Income")

    def removeIncome(self):
        items = []
        # items.append("None")
        for income in self.profile.income:
            items.append(income.description)
        self.addPopup3("Remove Income", "Select The Income You Want To Remove",
                       lambda:  self.updateProfile(), items)

    def addExpense(self):
        self.addPopup1("Add Monthly Expense:", lambda: self.updateProfile(), "Expense")

    #def addOneTimeExpense(self):
    #    self.addPopup2("Add One-Time Expense", lambda: self.updateProfile(), "Expense")
    def addDebt(self):
        self.addPopup6("Add New Liability/Debt:", lambda: self.updateProfile())

    def removeDebt(self):
        items = []
        # items.append("None")
        for liability in self.profile.liability:
            items.append(liability.description)

        self.addPopup3("Remove Debt", "Select The Liability You Want To Remove",
                       lambda: self.updateProfile(), items)
    def removeExpense(self):
        items = []
        #items.append("None")
        for expense in self.profile.expense:
            items.append(expense.description)
        self.addPopup3("Remove Expense", "Select The Expense You Want To Remove",
                       lambda:  self.updateProfile(), items)

    def addAsset(self):
        self.addPopup4("Add Asset", lambda: self.updateProfile())

    def removeAsset(self):
        items = []
        #items.append("None")
        for asset in self.profile.asset:
            items.append(asset.description)

        self.addPopup3("Remove Asset", "Select The Asset You Want To Remove",
                       lambda: self.updateProfile(), items)

    def loadMenu(self, texts, funcs):
        self.clearButtons()
        for i in range(len(texts)):
            self.buttons.append(tk.Button(master=self.window, command=funcs[i], text=texts[i],
                                          width=20, height=5))
            self.buttons[i].grid(row=2, column=i, padx=0, pady=5, sticky=tk.NSEW)
            self.window.grid_columnconfigure(i, weight=1)

    def clearButtons(self):
        for i in range(len(self.buttons)):
            self.buttons[i].destroy()
            self.window.grid_columnconfigure(i, weight=0)

        self.buttons.clear()

    def income(self):
        #self.loadMenu(["Add Monthly Income", "Add One-Time Income", "Remove Income", "Back [<-]", ""],
        self.loadMenu(["Add Monthly Income", "Remove Income", "Back [<-]"],
                      [self.addIncome,  self.removeIncome, self.mainMenu])
                      #[self.addIncome, self.addOneTimeExpense, self.removeIncome, self.mainMenu, self.mainMenu])

    def expenses(self):
        #self.loadMenu(["Add Monthly Expenses", "Add One-Time Expense", "Remove Expense", "Back [<-]", ""],
        self.loadMenu(["Add Monthly Expenses", "Remove Expense", "Back [<-]"],
                      [self.addExpense, self.removeExpense, self.mainMenu])

    def assets(self):
        self.loadMenu(["Add Asset", "Remove Asset", "Back [<-]"],
                      [self.addAsset, self.removeAsset, self.mainMenu])

    def debt(self):
        self.loadMenu(["Add Debt", "Remove Debt", "Back [<-]"],
                      [self.addDebt, self.removeDebt, self.mainMenu])

    def other(self):
        self.loadMenu(["Set Inflation", "Back [<-]", "", "", ""],
                      [self.mainMenu, self.mainMenu, self.mainMenu, self.mainMenu, self.mainMenu])

    def quit(self):
        sys.exit()
    def new(self):
        self.profile = Profile()
        self.profile.loadFromFile('default.json')
        newFilename = ""
        while newFilename == "":
            newFilename = tkinter.simpledialog.askstring("Enter a Filename", "Please enter a filename. The .stf extension will be added automatically.") + ".stf"
        self.myFiles.append(newFilename)
        self.profile.saveToFile(newFilename)
        self.mainMenu()
    def last(self):
        self.profile = Profile()
        s = self.myFiles[0].split('?')
        self.profile.loadFromFile(s[0])
        self.mainMenu()
    def open(self):
        self.profile = Profile()
        oldFilename = ""
        filesFound = "Existing Files: "
        for x in self.myFiles:
            filesFound = filesFound + x.split(".stf")[0] + " "
        while oldFilename == "" or oldFilename is None:
            oldFilename = tkinter.simpledialog.askstring("Enter a Filename to open",
                                                         filesFound)
        #print(oldFilename)
        for x in self.myFiles:
            if x.split(".stf")[0] != oldFilename:
                self.myFiles.remove(x)

        oldFilename += ".stf"
        self.profile.loadFromFile(oldFilename)
        #self.myFiles.append(oldFilename)
        #self.profile.saveToFile(oldFilename)
        self.mainMenu()