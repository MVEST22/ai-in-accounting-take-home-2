"""Run with the extracted ExamStudio materials directory as the argument."""
from pathlib import Path
import json, sys, sqlite3, shutil
from collections import defaultdict
from openpyxl import load_workbook
from statistics import linear_regression
src = Path(sys.argv[1])
out = Path(__file__).parent / 'dist/data'
out.mkdir(exist_ok=True)
for pattern, name in [('*Case4*.xlsx','journal.xlsx'),('Chinook_Sqlite.sqlite','chinook.sqlite'),('data.xlsm','restaurant.xlsm')]:
    shutil.copyfile(next(src.rglob(pattern)),out/name)
def rows(book,sheet):
    return list(book[sheet].values)[1:]
journal=load_workbook(out/'journal.xlsx',read_only=True,data_only=True)
lookup=[(b,c,a.strip().split('|')[0]) for a,b,c in rows(journal,'PreparerInfo')]
lines=[[i+2,r[0],r[3],r[2],r[9]] for i,r in enumerate(rows(journal,'JELineItems'))]
(out/'journal.json').write_text(json.dumps(dict(lookup=lookup,lines=lines)))
db=sqlite3.connect(out/'chinook.sqlite')
sql=[
 ('How many invoices are in the database?', 'SELECT COUNT(*) FROM Invoice'),
 ('How many invoices have a total strictly above $20?', 'SELECT COUNT(*) FROM Invoice WHERE Total > 20'),
 ('How many invoices belong to customers based in Brazil, Argentina or Chile?', "SELECT COUNT(*) FROM Invoice i JOIN Customer c ON c.CustomerId=i.CustomerId WHERE c.Country IN ('Brazil','Argentina','Chile')"),
 ('How many customers list a company?', "SELECT COUNT(Company) FROM Customer WHERE TRIM(Company) <> ''")]
book=load_workbook(out/'restaurant.xlsm',read_only=True,data_only=True)
daily=defaultdict(float)
for r in rows(book,'salesData'):daily[r[0]]+=r[5]
weather={r[0]:r[3] for r in rows(book,'weatherData')}
dates=sorted(d for d in daily if isinstance(weather.get(d),(int,float)))
fit=linear_regression([weather[d] for d in dates],[daily[d] for d in dates])
exams=[
 dict(name='Hotel journal entries',topic='Excel · ETL',file='journal.xlsx',desc='Reconcile the hotel ledger and identify who prepared each entry.',questions=[
 ['How many journal lines are in JELineItems?',len(lines),'Count populated rows below the header. Each line represents one posting.'],
 ['How many distinct journal entry numbers are there?',len(set(r[1] for r in lines)),'Use UNIQUE on JENumber and count its rows. An entry can have multiple lines.'],
 ['What is the total debit amount, to two decimals?',round(sum(r[7] or 0 for r in rows(journal,'JELineItems')),2),'Sum the Debit column without offsetting the credits.'],
 ['How many lines have no matching preparer when both PreparerID and BusinessUnitID are required?',sum((r[2],r[3]) not in {(a,b) for a,b,c in lookup} for r in lines),'Match on both fields. Count missing lookup pairs before assigning any name.']]),
 dict(name='Chinook invoices',topic='SQL · Aggregation',file='chinook.sqlite',desc='Query invoice thresholds and trace customer geography through a join.',questions=[[q,db.execute(s).fetchone()[0],s] for q,s in sql]),
 dict(name='Restaurant sales',topic='Excel · Regression',file='restaurant.xlsm',desc='Build a daily sales series and estimate its relationship with temperature.',questions=[
 ['Sum netTotal by date in salesData. How many distinct sales dates are there?',len(daily),'Group salesData by date, summing netTotal across all menu items.'],
 ['Join daily sales to weatherData by date. How many sales dates have a numeric tmax?',len(dates),'Keep each sales date once and exclude dates without a numeric maximum temperature.'],
 ['Regress daily net sales on same-day tmax with an intercept. What is the slope, rounded to two decimals?',round(fit.slope,2),'Use SLOPE(daily sales, tmax) on matched dates. It measures the change in fitted daily sales per degree.'],
 ['Using the full-precision coefficients, what daily net sales does this model predict at tmax = 60? Round to two decimals.',round(fit.intercept+60*fit.slope,2),'Use INTERCEPT(daily sales, tmax) + 60 × SLOPE(daily sales, tmax). This is a fitted association.']])]
(out/'exams.json').write_text(json.dumps(exams,indent=2))
