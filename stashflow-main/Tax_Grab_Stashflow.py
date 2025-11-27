from urllib.request import Request, urlopen

req = Request(
    url='https://data.ontario.ca/dataset/6e252f87-6578-4929-a4f0-21b6fc0bfe4f/resource/feaa1663-1067-495a-b8ff-a6de5feeb9f5/download/personal-income-tax-rates-en.csv',
    #headers={'User-Agent': 'Mozilla/5.0'})
    headers={"User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_11_6) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/57.0.2987.133 Safari/537.36"})


webpage = urlopen(req).read()
webpage = str(webpage)
index = webpage.index("Tax Rates")
webpage1 = webpage[:index]
index2 = webpage.rindex("income bracket,")
webpage2 = webpage[index:]
webpage2 = webpage2[:index2]

bracket_index_list_ontario = []
for x in range(len(webpage1)-10):
    if webpage1[x] == "$":
        index = []
        for i in range(len(webpage1)):
            if webpage1[x + i] == " " or webpage1[x+i] == "\"":
                index = "".join([str(item) for item in index])
                bracket_index_list_ontario.append(index)
                break
            else:
                index.append(webpage1[x + i])

tax_index_list = []
for x in range(len(webpage2)-10):
    if webpage2[x] == ",":
        index = []
        for i in range(len(webpage2)):
            if webpage2[x + i] == "\\":
                index = "".join([str(item) for item in index])
                tax_index_list.append(index)
                break
            else:
                index.append(webpage2[x + i])

numb_list = ['1', '2','3','4','5','6','7','8','9','.']

tax_list_ontario = []
for tax in tax_index_list:
    if "." in tax:
        tax_list_ontario.append(tax)

for bracket in range(len(bracket_index_list_ontario)-1, 0, -1):
    if bracket % 2 == 0:
        bracket_index_list_ontario.remove(bracket_index_list_ontario[bracket])
bracket_index_list_ontario.remove(bracket_index_list_ontario[0])

for bracket in range(len(bracket_index_list_ontario)):
    bracket_index_list_ontario[bracket] = bracket_index_list_ontario[bracket].replace(',', '')
    bracket_index_list_ontario[bracket] = bracket_index_list_ontario[bracket].replace('$', '')
    bracket_index_list_ontario[bracket] = float(bracket_index_list_ontario[bracket])

for tax in range(len(tax_list_ontario)):
    tax_list_ontario[tax] = tax_list_ontario[tax].replace(',', '')
    tax_list_ontario[tax] = tax_list_ontario[tax].replace('%', '')
    tax_list_ontario[tax] = float(tax_list_ontario[tax])

print(bracket_index_list_ontario)
print(tax_list_ontario)

req = Request(
    url='https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/income-statistics-gst-hst-statistics/individual-tax-statistics-tax-bracket/individual-tax-statistics-tax-bracket-2023-edition-2021-tax-year.html',
    headers={'User-Agent': 'Mozilla/5.0',
             "Cookie" : "WSALB=C8auVTN68VpXo9AGxgPfzyKGXSpTflZAxpjePuIbcrS1RGYSxpski17fFP48px9a4Dz8+Fexrvy29CXFzvFUxBStZ7cYN7VxpQz/RJ5Xh067TSEOxntLk7gBSRsq; AWSALBCORS=C8auVTN68VpXo9AGxgPfzyKGXSpTflZAxpjePuIbcrS1RGYSxpski17fFP48px9a4Dz8+Fexrvy29CXFzvFUxBStZ7cYN7VxpQz/RJ5Xh067TSEOxntLk7gBSRsq; aka-ca-site-token=dc7519b819aa0300ea5f5b650500000078a40200; ak_bmsc=B244855843418E6E7A247BE0E8110264~000000000000000000000000000000~YAAQ3HUZuEp5vduLAQAAFaru7BVeSMIDD6GkATzeyVwV/stfoeMzujvXlOdl5Rmc4Q/wMPMyKLCiCeqELsagB4CJY7VejnKdcAmuDzpyBEXUMyLCECpXmO4JwgJqKQlfO3K40l91CvP+wOGoGxOMzRTnIfhsGXQE4dTxkZdXuX9LJui/zXicIXwPLGir/dkisnYZra4lXogvWFvu7ZPouw4eYUvruf/KauyaWbfSrb7QBqig9BZRi/LXqKJKsscI42B7QbMf2Vu8uwQ7vcBL6rj1CBPv32Q/u3DKRjTlo4giRiGxzrWIKtHLyquYK3h1cgPJBvKK9dIuuMttVBJeAJzTodhpaGPNx+eTwSNd+sgYyYLGFXGv658BTgTde0O1rn2rC345O1g=; mbox=session#33d4a79979e844799a58c19c36b12980#1700489007; at_check=true; AMCVS_A90F2A0D55423F537F000101%40AdobeOrg=1; bm_sv=F34D3A00B147A48BA8DFCB804888F8DE~YAAQ3HUZuFF5vduLAQAAcazu7BWxownCMGlyS93Fe/wEJTehlFVAAdoEMBP2BZXNSNmPs36MRWxZXv7Wep+lE7kjCh336iCbSiXp7houso1V7Hywn1o55wmGzDajiI+YNTCkcWL1BBABtHg+6KeZt2tNU1Xtvn8N7n7O1f30hdNSXVUV7x4z2im78iHNDLnHo15wP+Nf2frvoEG02Z+lYlOSTSHkyV/pgProN4GcFUsFO/3FnXQCsGiWwTMxzuM=~1; gpv_pt=Individual%20Tax%20Statistics%20by%20Tax%20Bracket%202023%20Edition%20%282021%20tax%20year%29; gpv_pthl=null-eng; gpv_pc=Canada%20Revenue%20Agency; gpv_pqs=blank%20query%20string; gpv_url=www.canada.ca%2Fen%2Frevenue-agency%2Fprograms%2Fabout-canada-revenue-agency-cra%2Fincome-statistics-gst-hst-statistics%2Findividual-tax-statistics-tax-bracket%2Findividual-tax-statistics-tax-bracket-2023-edition-2021-tax-year.html; s_ips=855; s_tp=7223; s_cc=true; s_plt=0.97; s_ppv=Individual%2520Tax%2520Statistics%2520by%2520Tax%2520Bracket%25202023%2520Edition%2520%25282021%2520tax%2520year%2529%2C62%2C12%2C4455%2C5%2C8; AMCV_A90F2A0D55423F537F000101%40AdobeOrg=179643557%7CMCIDTS%7C19682%7CMCMID%7C43171698284864108740937961932599443742%7CMCAID%7CNONE%7CMCOPTOUT-1700494414s%7CNONE%7CvVersion%7C5.5.0"
             })


webpage = urlopen(req).read()
webpage = str(webpage)
index = webpage.index("scope=\"col\">Tax rate<")
webpage1 = webpage[index:]
index2 = 550
webpage1 = webpage1[:index2]

bracket_index_list_federal = []

for x in range(len(webpage1)-10):
    if webpage1[x] == "$":
        index = []
        for i in range(len(webpage1)):
            if webpage1[x + i] == " " or webpage1[x+i] == "<":
                index = "".join([str(item) for item in index])
                bracket_index_list_federal.append(index)
                break
            else:
                index.append(webpage1[x + i])

tax_index_list = []
for x in range(len(webpage1)-10):
    if webpage1[x] == ">":
        index = []
        for i in range(len(webpage1)):
            if webpage1[x + i] == "%":
                index = "".join([str(item) for item in index])
                tax_index_list.append(index)
                break
            else:
                index.append(webpage1[x + i])
                if len(index) > 10:
                    break

numb_list = ['1', '2','3','4','5','6','7','8','9','.']

for bracket in range(len(bracket_index_list_federal)-1, 0, -1):
    if bracket % 2 == 0:
        bracket_index_list_federal.remove(bracket_index_list_federal[bracket])
bracket_index_list_federal.remove(bracket_index_list_federal[0])

for bracket in range(len(bracket_index_list_federal)):
    bracket_index_list_federal[bracket] = bracket_index_list_federal[bracket].replace(',', '')
    bracket_index_list_federal[bracket] = bracket_index_list_federal[bracket].replace('$', '')
    bracket_index_list_federal[bracket] = float(bracket_index_list_federal[bracket])

for tax in range(len(tax_index_list)):
    tax_index_list[tax] = tax_index_list[tax].replace(',', '')
    tax_index_list[tax] = tax_index_list[tax].replace('%', '')
    tax_index_list[tax] = tax_index_list[tax].replace('>', '')
    tax_index_list[tax] = float(tax_index_list[tax])

print(bracket_index_list_federal)
print(tax_index_list)

del webpage1, webpage2, webpage, req
