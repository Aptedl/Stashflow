import json
import datetime


class Asset:
    #"description":"Car","value":15000.00,"pay":0,"frequency":12,"taxed":0,"rateID":0,"startID":1,"endID":4, "interestID":0, "Capital":0, "RESP":0
    def __init__(self, description = "", value = -1, frequency=0.0, taxed=-1, rateID=-1,
                 startID=-1, endID=-1, interestID=-1, capital=-1, RESP=-1):
        self.description = description  # Name of this asset
        self.value = value  # Value in dollars
        self.frequency = frequency  # Whether this asset changes in value over time
        self.taxed = taxed  # Whether changes in value affect taxable income
        self.rateID = rateID  # Indicates the rate
        self.startID = startID  # Defaulting to 0 meaning annually, 1 being only in a year when this is sold
        self.endID = endID  # Meaning, the year you acquired it, IE: current_year + 0
        self.interestID = interestID  # Meaning, like a painting, you can't sell parts of it, or if False, like a bank account,
        # you can pull small amounts out or add cash in
        self.capital = capital  # Capital gains - like paintings are taxed at half the rate
        self.RESP = RESP  # if it is liquid
    def makeFromDictionary(self,dictionary):
        self.description = dictionary['description']
        self.value = dictionary['value']
        self.frequency = dictionary['frequency']
        self.taxed = dictionary['taxed']
        self.rateID = dictionary['rateID']
        self.startID = dictionary['startID']
        self.endID = dictionary['endID']
        self.interestID = dictionary['interestID']
        self.capital = dictionary['capital']
        self.RESP = dictionary['RESP']
class Liability:
    #"description":"Car","value":15000.00,"pay":0,"frequency":12,"taxed":0,"rateID":0,"startID":1,"endID":4, "interestID":0, "Capital":0, "RESP":0
    def __init__(self, description = "", value = -1, frequency=0.0, taxed=-1, rateID=-1,
                 startID=-1, endID=-1, interestID=-1, pay=-1):
        self.description = description  # Name of this asset
        self.value = value  # Value in dollars
        self.frequency = frequency  # Whether this asset changes in value over time
        self.taxed = taxed  # Whether changes in value affect taxable income
        self.rateID = rateID  # Indicates the rate
        self.startID = startID  # Defaulting to 0 meaning annually, 1 being only in a year when this is sold
        self.endID = endID  # Meaning, the year you acquired it, IE: current_year + 0
        self.interestID = interestID  # Meaning, like a painting, you can't sell parts of it, or if False, like a bank account,
        # you can pull small amounts out or add cash in
        self.pay = pay  # Payment amount if it overrides interest rate -1 if interest rate should be used.

    def makeFromDictionary(self,dictionary):
        self.description = dictionary['description']
        self.value = dictionary['value']
        self.frequency = dictionary['frequency']
        self.taxed = dictionary['taxed']
        self.rateID = dictionary['rateID']
        self.startID = dictionary['startID']
        self.endID = dictionary['endID']
        self.interestID = dictionary['interestID']
        self.pay = dictionary['pay']

class Income:
    #def __init__(self, description="", value=-1, startM, startD, startY,
        #         endM, endD, endY, frequency, taxable):
    #{"description":"job","value":3000.00,"frequency":12,"taxed":1,"rateID":0,"startID":1,"endID":4},
    def __init__(self,description = "", value = -1, frequency = -1, taxed = -1, rateID = -1, startID = -1, endID = -1):
        self.description = description  # Name of the income source
        self.value = value  # The amount of income
        self.frequency = frequency  # The amount of times you gat paid the value per year (12 would be monthly)
        self.taxed = taxed  # True if the government can tax this income source
        self.rateID = rateID  # inflation rate for this income
        self.startID = startID  # Starting date of the income (currentyear + start)
        self.endID = endID  # Ending date of the income (currentyear + end)

    def makeFromDictionary(self,dictionary):
        self.description = dictionary['description']
        self.value = dictionary['value']
        self.frequency = dictionary['frequency']
        self.taxed = dictionary['taxed']
        self.rateID = dictionary['rateID']
        self.startID = dictionary['startID']
        self.endID = dictionary['endID']

class Expense:
    #def __init__(self, description="", value=-1, startM, startD, startY,
        #         endM, endD, endY, frequency, taxable):
    #{"description":"job","value":3000.00,"frequency":12,"taxed":1,"rateID":0,"startID":1,"endID":4},
    def __init__(self,description = "", value = -1, frequency = -1, taxed = -1, rateID = -1, startID = -1, endID = -1):
        self.description = description  # Name of the income source
        self.value = value  # The amount of income
        self.frequency = frequency  # The amount of times you gat paid the value per year (12 would be monthly)
        self.taxed = taxed  # True if the government can tax this income source
        self.rateID = rateID  # inflation rate for this income
        self.startID = startID  # Starting date of the income (currentyear + start)
        self.endID = endID  # Ending date of the income (currentyear + end)

    def makeFromDictionary(self,dictionary):
        self.description = dictionary['description']
        self.value = dictionary['value']
        self.frequency = dictionary['frequency']
        self.taxed = dictionary['taxed']
        self.rateID = dictionary['rateID']
        self.startID = dictionary['startID']
        self.endID = dictionary['endID']
class Rate:
    def __init__(self,description="",id=-1,frequency=-1,rate=-1):
        self.description = description
        self.id = id
        self.frequency = frequency
        self.rate = rate
    def makeFromDictionary(self,dictionary):
        self.description = dictionary['description']
        self.id = dictionary['id']
        self.frequency = dictionary['frequency']
        self.rate = dictionary['rate']
class Milestone:
    def __init__(self, description = "", id = -1, start = -1):
        self.description = description
        self.id = id
        self.start = start
    def makeFromDictionary(self,dictionary):
        self.description = dictionary['description']
        self.id = dictionary['id']
        self.start = dictionary['start']
class Profile:
    def __init__(self):
        today = datetime.date.today()
        self.year = int(today.year)
        self.age = 21
        self.rate = []
        self.milestone = []
        self.income = []
        self.expense = []
        self.liability = []
        self.asset = []
        self.provincial = {"bracket": [49231.0, 98463.0, 150000.0, 220000.0],
         "rate": [5.05, 9.15, 11.16, 12.16, 13.16]},

        self.federal = {"bracket": [49020.0, 98040.0, 151978.0, 216511.0],
        "rate": [15.0, 20.5, 26.0, 29.0, 33.0]}
        #self.income = []
        #self.expenses = []
        #self.age = 0
        #self.retirement_age = 0
        #self.inheritance_payout = 50  # Death year
        #self.inflation_rate = 0
        #self.assets = []
        #self.liabilities = 0
        #self.children = 0
        #self.gifts = 0
        #self.OAS = 0
        #self.CPP = 0
        #self.filename = "stashflow.json"

        # TEMPORARY CODE


    def loadFromFile(self, filename=None):
        #filename = filename or self.filename
        try:
            with open(filename, "r") as f:
                data = json.loads(f.read())
                t = data.get("rate", 0)
                for i in t:
                    r = Rate()
                    r.makeFromDictionary(i)
                    self.rate.append(r)
                t = data.get("income", 0)
                for i in t:
                    r = Income()
                    r.makeFromDictionary(i)
                    self.income.append(r)
                self.age = data.get("age", 0)
                self.year = data.get("year", 0)
                t = data.get("milestone", 0)
                for i in t:
                    r = Milestone()
                    r.makeFromDictionary(i)
                    self.milestone.append(r)
                t = data.get("expense", 0)
                for i in t:
                    r = Expense()
                    r.makeFromDictionary(i)
                    self.expense.append(r)
                t = data.get("liability", 0)
                for i in t:
                    r = Liability()
                    r.makeFromDictionary(i)
                    self.liability.append(r)
                t = data.get("asset", 0)
                for i in t:
                    r = Asset()
                    r.makeFromDictionary(i)
                    self.asset.append(r)
                self.federal = data.get("federal", 0)
                self.provincial = data.get("provincial", 0)

        except FileNotFoundError:
            print(f"File '{filename}' not found.")
        except Exception as e:
            print(f"Error while reading file: {e}")

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__,
                          sort_keys=True, indent=4)
    def saveToFile(self, filename=None):
        f = open(filename,"w")
        #print(self.toJSON())
        f.write(self.toJSON())
        f.close()
        #f.write("{")
        #f.write("year")
    def remAsset(self, description):
        for a in self.asset:
            if a.description == description:
                self.asset.remove(a)

    def addAsset(self, v):
        self.asset.append(Asset(
            v[0].get(),
            int(v[1].get()),
            int(v[2].get()),
            int(v[3].get() == "True"),
            int(v[4].get().split("?")[1]),
            int(v[5].get().split("?")[1]),
            int(v[6].get().split("?")[1]),
            int(v[7].get().split("?")[1]),
            int(v[8].get() == "True"),
            int(v[9].get() == "True")))


    def addLiability(self, v):
        d = ["Weekly", "Bi-Weekly", "Monthly", "Yearly"]
        e = [52, 26, 12, 1]
        freq = 0
        for i in range(len(d)):
            if v[2].get() == d[i]:
                freq = e[i]
                break
        self.liability.append(Liability(
            v[0].get(),
            int(v[1].get()),
            int(freq),
            int(v[3].get() == "True"),
            int(v[4].get().split("?")[1]),
            int(v[5].get().split("?")[1]),
            int(v[6].get().split("?")[1]),
            int(v[7].get().split("?")[1]),
            int(v[8].get())))
    def addIncome(self, v):
        d = ["Weekly", "Bi-Weekly", "Monthly", "Yearly"]
        e = [52, 26, 12, 1]
        freq = 0
        for i in range(len(d)):
            if v[2].get() == d[i]:
                freq = e[i]
                break
        self.income.append(Income(v[0].get(),
                                int(v[1].get()),
                                int(freq),
                                int(v[3].get()=="Yes"),
                                int(v[4].get().split("?")[1]),
                                int(v[5].get().split("?")[1]),
                                int(v[6].get().split("?")[1])))
        #print(self.income[0].value, "INC GOT THERE")

    def addExpense(self, v):
        d = ["Weekly", "Bi-Weekly", "Monthly", "Yearly"]
        e = [52, 26, 12, 1]
        freq = 0
        for i in range(len(d)):
            if v[2].get() == d[i]:
                freq = e[i]
                break
        self.expense.append(Income(v[0].get(),
                                  int(v[1].get()),
                                  int(freq),
                                  int(v[3].get() == "Yes"),
                                  int(v[4].get().split("?")[1]),
                                  int(v[5].get().split("?")[1]),
                                  int(v[6].get().split("?")[1])))
        #print(self.expense[0].value, "INC GOT THERE")

#profile = Profile()
#profile.loadFromFile()


#profile = Profile()
#profile.loadFromFile()
