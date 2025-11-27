from datetime import datetime

#puts assets into self.y and years into self.x, followed by cashflow into self.incomes and self.expenses
def calculateAll(graph,profile):

    graph.x = getX(profile)


    graph.incomes = getIncomes(profile,graph)
    graph.expenses = getExpenses(profile,graph)

    graph.y = getY(profile,graph) #assetts-liabilities
    #print(graph.x)
    #print(graph.y)
    #print(graph.incomes)
    #print(graph.expenses)
    #print(profile.federal['bracket'])
    #[49020.0, 98040.0, 151978.0, 216511.0]

    #gets basic incomes - doesn't calculate rate of inflation yet or tax or effect of loans/investment on cashflow
def getY(profile,graph):
    assets = []
    year = profile.year
    for i in range(len(graph.x)):
        assets.append(0.0)
    for i in profile.asset:
        start,end = getStartEnd(profile,i.startID,i.endID)
        for j in range(start,end):
            assets[j-year]+=i.value
            if (i.taxed > 0):
                graph.incomes[j-year] += i.value * i.frequency * getRate(profile,i.interestID)
            else:
                graph.incomes[j - year] += i.value * i.frequency * getRate(profile,i.interestID)
    liabilities = []
    for i in range(len(graph.x)):
        liabilities.append(0.0)
    for i in profile.liability:
        start,end = getStartEnd(profile,i.startID,i.endID)
        for j in range(start,end):
            liabilities[j-year]+=i.value
            if (i.taxed > 0):
                graph.expenses[j - year] += i.value * getRate(profile,i.interestID) + i.frequency*i.pay
            else:
                graph.expenses[j - year] += i.value * getRate(profile,i.interestID) + i.frequency*i.pay
    final = []
    final.append(graph.incomes[0] - graph.expenses[0])
    for i in range(len(graph.x)-1):
        final.append(graph.incomes[i+1] - graph.expenses[i+1]+final[i])
    #print(final)
    for i in range(len(graph.x)):
        final[i] = final[i] + assets[i] - liabilities[i]
    return final
def getRate(profile,rateID):
    for j in profile.rate:
        if j.id == rateID:
            return j.rate

def getRates(profile):
    r = []
    for j in profile.rate:
        r.append(j.description + " " + str(j.rate) + "?" + str(j.id))
    return r

def getMilestones(profile):
    r = []
    for j in profile.milestone:
        r.append(j.description + " " + str(j.start) + "?" + str(j.id))
    return r
def getStartEnd(profile,startID,endID):
    start = 0
    end = 0
    for j in profile.milestone:
        if j.id == startID:
            start = j.start
        if j.id == endID:
            end = j.start
    return start,end
def getIncomes(profile,graph):
    taxable = []
    taxfree = []
    year = profile.year
    for i in range(len(graph.x)):
        taxable.append(0.0)
        taxfree.append(0.0)
    for i in profile.income:
        # get start and end years
        start,end = getStartEnd(profile,i.startID,i.endID)
            #put into taxable
        for j in range(start,end):
            if (i.taxed > 0):
                taxable[j-year] += i.value * i.frequency
            else:
                taxfree[j - year] += i.value * i.frequency
            #put into taxfree
    return taxable

def getExpenses(profile, graph):
    taxable = []
    taxfree = []
    year = profile.year
    for i in range(len(graph.x)):
        taxable.append(0.0)
        taxfree.append(0.0)
    for i in profile.expense:
        # get start and end years
        start = 0
        end = 0
        for j in profile.milestone:
            if j.id == i.startID:
                start = j.start
            if j.id == i.endID:
                end = j.start

            # put into taxable
        for j in range(start, end):
            if (i.taxed > 0):
                taxable[j - year] += i.value * i.frequency
            else:
                taxfree[j - year] += i.value * i.frequency
            # put into taxfree
    return taxfree
def getX(profile):
    farthestDate = profile.year
    x = []
    for i in range(len(profile.milestone)):
        if profile.milestone[i].start > farthestDate:
            farthestDate = profile.milestone[i].start
    for i in range(profile.year, farthestDate+1):
        x.append(i)
    return x

def inf(x, inflationRate):
    return x * (1 + inflationRate)


"""
Federal tax bracket	Federal tax rates
$50,197 or less	        15.00%
$50,198 to $100,392	    20.50%
$100,393 to $155,625	26.00%
$155,626 to $221,708	29.00%
more than $221,708	    33.00%

Ontario tax bracket	Ontario tax rates
$46,226 or less	        5.05%
$46,227 to $92,454	    9.15%
$92,455 to $150,000	    11.16%
$150,001 to $220,000	12.16%
more than $220,000	    13.16%
"""

def tax(income,data):
    lastBracket = 0
    tax = 0
    brackets = data["bracket"]
    rates = data["rate"]
    if income <= brackets[0]:
        return 0
    for i in range(len(brackets)):
        if income >= brackets[i]:
            tax += (brackets[i]-brackets[i-1]) * rates[i]/100
        else:
            tax += (income - brackets[i-1])*rates[i]/100
            break
    if income > brackets[len(brackets)-1]:
        tax += (income - brackets[len(brackets)-1]) * (rates[len(brackets)]/100)
    return tax

# income: Your current yearly income
# ir: The current inflation rate (as a decimal 0.00-1.00)
def calculateTax(income, ir):
    federalTax = 0
    if (income <= inf(50197, ir)): federalTax = 0.15
    if (inf(50197, ir) < income <= inf(100392, ir)): federalTax = 0.205
    if (inf(100392, ir) < income <= inf(155625, ir)): federalTax = 0.26
    if (inf(155625, ir) < income <= inf(221708, ir)): federalTax = 0.29
    if (income > inf(221708, ir)): federalTax = 0.33

    provincialTax = 0
    if (income <= inf(46226, ir)): federalTax = 0.0505
    if (inf(46226, ir) < income <= inf(92454, ir)): federalTax = 0.0915
    if (inf(92454, ir) < income <= inf(150000, ir)): federalTax = 0.1116
    if (inf(150000, ir) < income <= inf(220000, ir)): federalTax = 0.1216
    if (income > inf(220000, ir)): federalTax = 0.1316

    result = 0
    result += (income * federalTax)
    result += (income * provincialTax)

    return result

# Income & expense list generator. Must pass in a list of income objects, the user's current age, the death age and
# the inflation rate. (all should be in Profile.py) The inflation rate MUST be a whole number (ie. 3 for 3%.)
# Furthermore, the inflation rate is only calculated once the expense starts (i.e. if you were gonna start paying
# $20K for a car loan 20 years from now, the $20K would not change until then):
def inc_exp_list(list_incs, age, death_age, inflation_rate):
    # Create some prerequisite lists, then set the user's current age, and calculate their birth year based off of that:
    taxable = []
    nontaxable = []
    birth_year = datetime.datetime.now().year - age

    # For each year from now until death:
    while age <= death_age:
        # Create some prequisite booleans and variables.
        added_tax = False
        added_notax = False
        total_inc_tax = 0
        total_inc_notax = 0

        # For each income source the user has:
        for i in list_incs:
            # If it applies to their current state (i.e. it has started by the current year, and hasn't ended), then add that amount to the taxable/nontaxable total:
            if i.startDate.year <= (birth_year + age) and (birth_year + age) <= i.endDate.year and i.taxable == True:
                # If this isn't the first calculation:
                if len(taxable) > 0:
                    # Get whatever the last amount was and apply this year's inflation to it:
                    to_add = (taxable[-1]) * (1 + inflation_rate / 100)
                    to_add = "%.2f" % to_add
                    to_add = float(to_add)
                else:
                    # Otherwise, if it's the first year, just keep what it is right now:
                    to_add = i.value

                # Add on the value, and set the boolean to True so a 0 won't be added for this year:
                total_inc_tax += to_add
                added_tax = True
            elif i.startDate <= (datetime.datetime(birth_year + age, 1, 1)) <= i.endDate and i.taxable == False:
                # No comments since this code is the same as the code above
                if len(taxable) > 0:
                    to_add = (taxable[-1]) * (1 + inflation_rate / 100)
                    to_add = "%.2f" % to_add
                    to_add = float(to_add)
                else:
                    to_add = i.value

                total_inc_notax += i.to_add
                added_notax = True

        # If there was an associated value, then append that value to the list. Otherwise, append 0, since the user didn't hvae any of that income source:
        if added_tax == True:
            taxable.append(total_inc_tax)
        else:
            taxable.append(0)

        if added_notax == True:
            nontaxable.append(total_inc_notax)
        else:
            nontaxable.append(0)

        # Add one to age so that the loop can continue:
        age += 1

    # Return the final lists:
    return taxable, nontaxable
