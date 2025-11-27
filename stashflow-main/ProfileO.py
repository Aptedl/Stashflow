import json
import datetime


class Asset:
    def __init__(self, description, value, originalValue, rate, variableValue, taxed,
                 taxTime, whole, acquired, capital, liquid):
        self.description = description  # Name of this asset
        self.value = value  # Value in dollars
        self.originalValue = originalValue
        self.variableValue = variableValue  # Whether this asset changes in value over time
        self.rate = rate  # Indicates the rate
        self.taxed = taxed  # Whether changes in value affect taxable income
        self.taxTime = taxTime  # Defaulting to 0 meaning annually, 1 being only in a year when this is sold
        self.acquired = acquired  # Meaning, the year you acquired it, IE: current_year + 0
        self.whole = whole  # Meaning, like a painting, you can't sell parts of it, or if False, like a bank account,
        # you can pull small amounts out or add cash in
        self.capital = capital  # Capital gains - like paintings are taxed at half the rate
        self.liquid = liquid  # if it is liquid


class Income:
    def __init__(self, description, value, startM, startD, startY, 
                 endM, endD, endY, frequency, taxable):
        self.description = description  # Name of the income source
        self.value = value  # The amount of income
        self.startM = startM  # Starting date of the income (currentyear + start)
        self.startD = startD  # Starting date of the income (currentyear + start)
        self.startY = startY  # Starting date of the income (currentyear + start)
        self.endM = endM  # Ending date of the income (currentyear + end)
        self.endD = endD  # Ending date of the income (currentyear + end)
        self.endY = endY  # Ending date of the income (currentyear + end)
        self.frequency = frequency  # The amount of times you gat paid the value per year (12 would be monthly)
        self.taxable = taxable  # True if the government can tax this income source


class Expense:
    def __init__(self, description, value, startM, startD, startY,
                 endM, endD, endY, frequency, taxable):
        self.description = description  # Name of the income source
        self.value = value  # The amount of income
        self.startM = startM  # Starting date of the income (currentyear + start)
        self.startD = startD  # Starting date of the income (currentyear + start)
        self.startY = startY  # Starting date of the income (currentyear + start)
        self.endM = endM  # Ending date of the income (currentyear + end)
        self.endD = endD  # Ending date of the income (currentyear + end)
        self.endY = endY  # Ending date of the income (currentyear + end)
        self.frequency = frequency  # The amount of times you gat paid the value per year (12 would be monthly)
        self.taxable = taxable  # True if the government can tax this income source

    def __init__(self, z):
        self.description = z["description"]  # Name of the income source
        self.value = z["value"]  # The amount of income
        self.startM = z["startM"]  # Starting date of the income (currentyear + start)
        self.startD = z["startD"]  # Starting date of the income (currentyear + start)
        self.startY = z["startY"]  # Starting date of the income (currentyear + start)
        self.endM = z["endM"]  # Ending date of the income (currentyear + end)
        self.endD = z["endD"]  # Ending date of the income (currentyear + end)
        self.endY = z["endY"]  # Ending date of the income (currentyear + end)
        self.frequency = z["frequency"]  # The amount of times you gat paid the value per year (12 would be monthly)
        self.taxable = z["taxable"]  # True if the government can tax this income source

class Profile:
    def __init__(self):
        self.income = []
        self.expenses = []
        self.age = 0
        self.retirement_age = 0
        self.inheritance_payout = 100  # Death year
        self.inflation_rate = 0
        self.assets = []
        self.liabilities = 0
        self.children = 0
        self.gifts = 0
        self.OAS = 0
        self.CPP = 0
        self.filename = "stashflow.json"
        self.annual_income = 120000
        self.monthly_expenses = 2500

        # TEMPORARY CODE

    def loadFromFile(self, filename=None):
        filename = filename or self.filename
        try:
            with open(filename, "r") as f:
                data = json.loads(f.read())
                self.income.append(data.get("annual_income", 0))
                t = data.get("monthly_expenses", 0)
                for i in t:
                    e = Expense(i)
                    print(e)
                    self.expenses.append(e)
                self.age = data.get("age", 0)
                self.retirement_age = data.get("retirement_age", 0)
                self.inflation_rate = data.get("inflation_rate", 0)
                self.assets.append(data.get("assets", 0))
                self.liabilities = data.get("liabilities", 0)
                self.children = data.get("children", 0)
                self.gifts = data.get("gifts", 0)
                self.OAS = data.get("OAS", 0)
                self.CPP = data.get("CPP", 0)
        except FileNotFoundError:
            print(f"File '{filename}' not found.")
        except Exception as e:
            print(f"Error while reading file: {e}")

    def addAsset(self, v):
        self.assets.append(Asset(v[0].get(), int(v[1].get()), 
                                 int(v[2].get()), int(v[3].get()), 
                                    v[4].get() == "Yes",
                                    v[5].get() == "Yes",
                                    v[6].get(), 
                                    v[7].get() == "Yes", 
                                    int(v[8].get()), 
                                    v[9].get() == "Yes", 
                                    v[10].get() == "Yes"))

    def addIncome(self, v):
        self.income.append(Income(v[0].get(),
                                int(v[1].get()),
                                v[2].get(),
                                int(v[3].get()),
                                int(v[4].get()),
                                v[5].get(),
                                int(v[6].get()),
                                int(v[7].get()),
                                v[8].get(),
                                v[9].get() == "Yes"))

    def addExpense(self, v):
        self.income.append(Income(v[0].get(),
                                int(v[1].get()),
                                v[2].get(),
                                int(v[3].get()),
                                int(v[4].get()),
                                v[5].get(),
                                int(v[6].get()),
                                int(v[7].get()),
                                v[8].get(),
                                v[9].get() == "Yes"))

#profile = Profile()
#profile.loadFromFile()
