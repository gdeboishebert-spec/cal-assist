import openpyxl

wb = openpyxl.load_workbook('Call_Assist_PL_Dashboard.xlsx', data_only=True)

print("=== Dashboard ===")
ws = wb['Dashboard']
for r in range(1, 15):
    print([ws.cell(r, c).value for c in range(1, 12)])

print("=== Actual mensuel ===")
ws = wb['Actual mensuel']
for r in range(1, 25):
    print([ws.cell(r, c).value for c in range(1, 15)])

print("=== Budget mensuel ===")
ws = wb['Budget mensuel']
for r in range(1, 25):
    print([ws.cell(r, c).value for c in range(1, 15)])

print("=== Variance ===")
ws = wb['Variance']
for r in range(1, 20):
    print([ws.cell(r, c).value for c in range(1, 10)])

