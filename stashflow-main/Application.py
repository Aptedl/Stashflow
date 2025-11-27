# Import all of the necessary libraries:
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from Profile import Profile
import Utility




# A class that contains all methods to do with the graphs:
class GraphFuncs:
    def __init__(self,awindow,aprofile):

        self.profile = aprofile
        self.window = awindow
        # Create some necessary global variables:
        self.graphNum = 1  # Odd = Net worth, Even = cash flow
        #graphNum = self.graphNum
        self.x = []
        self.y = []
        self.list_coords = []

        self.incomes = []
        self.expenses = []
        # MAIN CODE #
        Utility.calculateAll(self,aprofile) #puts assetts into self.y and years into self.x, followed by cashflow into self.incomes and self.expenses
        # Create objects so I can access the methods:
        #menu = Menu(window, data)
        accessGraphFuncs = self
        accessGraphFuncs.CashflowGraph()

        # Create the figure that the plot will be in:
        fig = Figure(figsize=(5, 5), dpi=100)
        fig.set_figwidth(10)
        #fig.set_figheight(5)
        fig.set_figheight(8)

        # Get the net worth graph created and working:
        self.plot1 = fig.add_subplot(111)
        self.plot1.set_title('Net Worth over Time')
        self.plot1.set_xlabel("Age in years")
        self.plot1.set_ylabel("$ in CAD")
        self.plot1.ticklabel_format(style='plain')
        NetWorthData = accessGraphFuncs.NetWorthGraph()
        self.plot1.plot(self.x, self.y)

        # Create the canvas for the graph to show in (i.e. the canvas will essentially be the window:)
        self.canvas = FigureCanvasTkAgg(fig, master=self.window)
        canvas = self.canvas
        canvas.get_tk_widget().grid_configure(column=0, columnspan=5, row=9, sticky=tk.NSEW)
        canvas.draw()

        """
        menubar = tk.Menu()
        file_menu = tk.Menu(menubar, tearoff=False)
        # Append the menu to the menubar.
        menubar.add_cascade(menu=file_menu, label="File")
        menubar.add_cascade(menu=file_menu, label="Exit")
        window.config(menu=menubar)

        file_menu.add_command(label="Create Profile", accelerator="Ctrl+N")
        file_menu.add_command(label="Open Profile", accelerator="Ctrl+M")
        """
        # Bind a click on the canvas to the plot_click() method:
        cid = fig.canvas.mpl_connect('button_press_event', lambda event: accessGraphFuncs.plot_click(event, self.graphNum))

        # Load in the right & left arrow pictures and put them on the screen, along with the instructions in the middle:
        rightArrow = tk.PhotoImage(file="images/Black_Right_Arrow.png")
        new_rArr = rightArrow.subsample(7, 7)
        #rArrButton = tk.Button(self.window, image=new_rArr, command=lambda: accessGraphFuncs.changeGraph("Next"))
        rArrButton = tk.Button(self.window, text="Right -->",command=lambda: accessGraphFuncs.changeGraph("Next"))
        rArrButton.grid(row=8, column=4)

        leftArrow = tk.PhotoImage(file="images/Black_Left_Arrow.png")
        new_lArr = leftArrow.subsample(7, 7)
#        lArrButton = tk.Button(self.window, image=new_lArr, command=lambda: accessGraphFuncs.changeGraph("Before"))
        lArrButton = tk.Button(self.window, text="<-- Left", command=lambda: accessGraphFuncs.changeGraph("Next"))
        lArrButton.grid(row=8, column=0)

        instructions = tk.Label(text="Change Graph using these Buttons")
        instructions.grid(row=8, column=1, columnspan=3)


    # A method that writes the raw net worth/cash flow lists to a .txt file:
    def textWrite(self, type, value):
        # Create/open the graphdata.txt file in write mode:
        file1 = open("graphdata.txt", "a")

        # If you're entering net worth, write the net worth to the file:
        if type == "Net Worth":
            file1.write(f"\nNet Worth: {value}")
            file1.close()
            return f"\nNet Worth: {value}"

        # If you're entering cash flow, write the cash flow to the file:
        if type == "Cash Flow":
            file1.write(f"\nCash Flow: {value}")
            file1.close()

    # A method that calculates the user's net worth by year:
    def NetWorthGraph(self):
        # A loop that goes until the user hits retirement age:
        '''for i in range(0, (data.retirement_age - data.age)):
            # If it's the first year:
            if i == 0:
                # Remove the user's expenses from their income:
                incPostExpenses = data.income[0].value - data.expenses[0].value
                # Remove inflation. This is done by figuring out what the amount is to remove by multiplying the
                # inflation rate in decimal by the income post-expenses, then subtracting that from the user's income
                # post-expenses:
                incPostInflation = incPostExpenses - (incPostExpenses * (data.inflation_rate / 100))
                # Append this value to the y list:
                y.append(incPostInflation)
            # Otherwise, do the same but add the incPostInflation value to the y whatever money the user already had
            # from previous years:
            else:
                currentIncome = y[i - 1]
                incPostExpenses = data.income - (data.expenses * 12)
                incPostInflation = incPostExpenses - (incPostExpenses * (data.inflation_rate / 100))
                finalInc = incPostInflation + currentIncome
                y.append(finalInc)

        # A loop that runs until death. 
        for i in range(0, ((data.inheritance_payout - data.retirement_age))):
            money_left = 0
            # Get the money the user has left:
            if (len(y) > 0):
                money_left = y[len(y) - 1]

            # Subtract expenses from the money they have left:
            moneyPostExpenses = 0
            
            if(len(data.expenses) > 0):
                moneyPostExpenses = money_left - (data.expenses[0].value * 12)
            # Remove inflation from that money:
            moneyPostInflation = moneyPostExpenses - (moneyPostExpenses * (data.inflation_rate / 100))
            y.append(moneyPostInflation)

        # Append all ages from their current age to their death year for the x-axis:
        for i in range(data.age, data.inheritance_payout):
            x.append(i)

        # Write to the text file the results:
        str = self.textWrite("Net Worth", y)
        return str
        '''
        pass
        #self.x = [1,2,3,4,5,6,7,8,9,10]
        #self.y = [120000,122000,125000,168000,123000,172000,200000,210000,225000,250000]

    # A method that calculates the user's cash flow by year:
    def CashflowGraph(self):
        '''
        data = self.data
        # Create some empty lists and calculate the user's annual expenses now so I don't have to later:
        exp = []
        inc = []

        annualExp = 0
        if(len(data.expense) > 0):
            annualExp = data.expense[0].value * 12

        # Until retirement, just add the user's expenses/income to exp/inc lists:
        for i in range(data.age, data.retirement_age):
            exp.append(annualExp)

        for i in range(data.age, data.retirement_age):
            inc.append(data.annual_income)

        # Post retirement, do the same, but inc is 0 since the user isn't making anything anymore:
        for i in range(data.retirement_age, data.inheritance_payout):
            exp.append(annualExp)

        for i in range(data.retirement_age, data.inheritance_payout):
            inc.append(0)

        # Write the results to the text file and return the lists:
        self.textWrite("Cash Flow", inc)
        return exp, inc
        '''
        #self.x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        #self.y = [120000, 122000, 125000, 168000, 123000, 172000, 200000, 210000, 225000, 250000]
        #return [110000, 132000, 125000, 168000, 123000, 172000, 200000, 210000, 225000, 250000],[120000, 122000, 125000, 168000, 123000, 172000, 200000, 210000, 225000, 250000]
        return self.expenses,self.incomes
        #return [3,5,5,5,5,5,5,5,5,5,5,34,3,5,435,34,52,4567,547,34,5,3245,2345,34,5,5,5,5,5,5,5,5,5,5,34,3,5,435,34,52,4567,547,34,5,3245,2345,34,5,5,5,5,5,5,5,5,5,5,34,3,5,435,34,52,4567,547,34,5,3245,2345,34,5,5,5,5,5,5,5,5,5,5,34,3,5,435,34,52,4567,547,34,5,3245,2345,34,5,5,5,5,5,5,5,5,5,5,34,3,5,435,34,52,4567,547,34,5,3245,2345,34],[3,5,5,5,5,5,5,5,5,5,5,34,3,5,435,34,52,4567,547,34,5,3245,2345,34,5,5,5,5,5,5,5,5,5,5,34,3,5,435,34,52,4567,547,34,5,3245,2345,34,5,5,5,5,5,5,5,5,5,5,34,3,5,435,34,52,4567,547,34,5,3245,2345,34,5,5,5,5,5,5,5,5,5,5,34,3,5,435,34,52,4567,547,34,5,3245,2345,34,5,5,5,5,5,5,5,5,5,5,34,3,5,435,34,52,4567,547,34,5,3245,2345,34]



    # A method that changes the graph the user is on when they click the arrows:
    def changeGraph(self, type):
        Utility.calculateAll(self,
                             self.profile)  # puts assetts into self.y and years into self.x, followed by cashflow into self.incomes and self.expenses
        # Import the global variables graphNum and list_coords
        x = self.x
        y = self.y
        graphNum = self.graphNum
        canvas = self.canvas
        list_coords = self.list_coords
        plot1 = self.plot1
        # Destroy any labels that may be currently on the screen:
        for label in list_coords:
            label.destroy()
        list_coords = []

        # IF the user clicked on the right arrow (i.e. they want to go the next graph):
        if type == "Next":
            if graphNum % 2 != 0:  # If their current graph is the net worth graph:
                # Change the graphNum variable by one:
                graphNum += 1

                # Run the CashflowGraph() method to get the data:
                exp, inc = self.CashflowGraph()
                #print(exp, inc, "ASD")

                # Clear the current plot, and graph the new one:
                plot1.clear()

                #plot1.bar(x, inc, bottom=exp,
                #          color="#4CAF50")  # Bottom = exp means that Matplotlib will put exp beneath this bar
                plot1.bar(x, inc, bottom=0,
                          color="#4CAF50")
                plot1.bar(x, exp, color="#f44336")
                plot1.set_title('Cash Flow over Time')
                plot1.set_xlabel("Age in years")
                plot1.set_ylabel("$ in CAD")
                plot1.ticklabel_format(style='plain')  # This means that no scientific notation will be used,
                # if possible
                canvas.draw()
            else:  # If their current graph is the cash flow graph:
                # Subtract 1 from graphNum
                graphNum -= 1
                
                self.NetWorthGraph()
                # Clear the current plot, and graph the new one (no method required for this one, since it was ran
                # upon start-up):
                plot1.clear()
                plot1.clear()
                plot1.plot(x, y)
                plot1.set_title('Net Worth over Time')
                plot1.set_xlabel("Age in years")
                plot1.set_ylabel("$ in CAD")
                plot1.ticklabel_format(style='plain')
                canvas.draw()
        elif type == "Before":
            if graphNum % 2 == 0:  # If their current graph is the cash flow graph:
                graphNum -= 1

                self.NetWorthGraph()
                plot1.clear()
                plot1.plot(x, y)
                plot1.set_title('Net Worth over Time')
                plot1.set_xlabel("Age in years")
                plot1.set_ylabel("$ in CAD")
                plot1.ticklabel_format(style="plain")
                canvas.draw()
            else:  # If their current graph is the net worth graph:
                graphNum -= 1
                exp, inc = self.CashflowGraph()
                plot1.clear()
                plot1.bar(x, exp, color="#f44336")
                plot1.bar(x, inc, bottom=exp, color="#4CAF50")
                plot1.set_title('Cash Flow over Time')
                plot1.set_xlabel("Age in years")
                plot1.set_ylabel("$ in CAD")
                plot1.ticklabel_format(style="plain")
                canvas.draw()
        self.graphNum = graphNum
    # The method that runs when the user clicks on the plot:
    def plot_click(self, event, type):
        # Access the list of coords so that you can delete the label that's contained within it. THIS MUST BE GLOBAL
        # SO THAT IT'S STORE BETWEEN FUNCTION CALLS
        list_coords = self.list_coords
        plot1 = self.plot1
        x = self.x
        y = self.y
        # If there's a label on the screen, remove it.
        try:
            to_remove = list_coords.pop()
            to_remove.destroy()
            for x in list_coords:
                x.destroy()
        except:
            pass

        if type % 2 != 0:
            # If the user clicks on the line:
            for line in plot1.get_lines():
                if line.contains(event)[0]:
                    # Get the x coordinate that the user clicked on, and determine the actual value of the y coordinate:
                    x_coord = int(event.xdata)
                    #print(x_coord)
                    y_val = "%.2f" % y[(x_coord - self.profile.year)] #removed the 21

                    # Create a string containing those values and display it where the user clicked using a Label:
                    coord_vals = f"Age: {x_coord}, Net Worth: {y_val}"
                    label = tk.Label(self.window, text=coord_vals)
                    cursor_x = self.window.winfo_pointerx() - self.window.winfo_rootx()
                    cursor_y = self.window.winfo_pointery() - self.window.winfo_rooty()
                    label.place(x=cursor_x, y=cursor_y)

                    # Add the label to the list of labels so that it can be removed later:
                    list_coords.append(label)

        else:
            exp, inc = self.CashflowGraph()
            # If the user clicks on the bargraphs:
            for patch in plot1.patches:
                if patch.contains(event)[0]:
                    # Get the x coordinate that the user clicked on:
                    x_coord = int(event.xdata)
                    #print(x_coord)
                    if x_coord < self.profile.year:
                        x_coord += 1
                    '''
                    # Determine the cash flow of the user, and set that to y_val:
                    if inc[x_coord - self.profile.year] > exp[x_coord - self.profile.year]:
                        inc_val = "%.2f" % inc[x_coord - self.profile.year]
                        exp_val = "%.2f" % exp[x_coord - self.profile.year]
                        y_val = float(inc_val) - float(exp_val)
                    else:
                        y_val = "%.2f" % exp[(x_coord - self.profile.year)]
                        y_val = float(y_val)
                        y_val *= -1
                    '''
                    y_val = inc[x_coord - self.profile.year] - exp[x_coord - self.profile.year]
                    # Create a string containing those values and display it where the user clicked using a Label:
                    coord_vals = f"Age: {x_coord}, Cash Flow: {y_val}"
                    label = tk.Label(self.window, text=coord_vals)
                    cursor_x = self.window.winfo_pointerx() - self.window.winfo_rootx()
                    cursor_y = self.window.winfo_pointery() - self.window.winfo_rooty()
                    label.place(x=cursor_x, y=cursor_y)

                    # Add the label to the list of labels so that it can be removed later:
                    self.list_coords.append(label)

#code for claculating assets (I don't know where to put this)
def calculate_assets(asset_list):
  for x in asset_list:
    if x.variableValue == True:
      count = x.acquired
      while count <= x.selldate:
        value = x.value+(x.value*(x.rate/100))
        count = count+1
    else: 
      value = x.value
    asset = data.Income(x.description,value,x.selldate,x.selldate,1,x.taxed,False)
    income_list.append(asset)
    if x.cost == True:
      assetcost = data.Expense(x.description,x.value,x.acquired,x.acquired,1,x.taxed)
      expence_list.append(assetcost)
