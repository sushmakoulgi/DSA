import csv
from  decimal import Decimal

def enumerate_file():
    with open("holdings_sample.csv",mode="r",newline="",encoding="utf-8") as file:
        reader=csv.DictReader(file)
        for row in reader:
            yield row


def process_file():
    row_number=1
    holdings=[]
    errors=[]
    for row in enumerate_file():
        if isvalid(row):
            holdings.append(row)
        else:
            errors.append(row)

    print(holdings)
    print(errors)

def isvalid(row):
    ticker=row["ticker"].strip().upper()
    quantity= row["quantity"].strip()
    price=row["price"].strip()

    if not ticker:
        return False
    if not quantity or not str.isdecimal(quantity) or  Decimal(quantity) <0:
        return False
    if not price or not str.isdecimal(price) or  Decimal(price) <0:
            return False

    return True

if __name__== "__main__":
    process_file()

