import openpyxl,sys
for f in sys.argv[1:]:
    wb=openpyxl.load_workbook(f,data_only=True,read_only=False)
    for ws in wb:
        print('##',f[-30:],ws.title,ws.max_row,ws.max_column)
        for r in ws.iter_rows(min_row=1,max_row=5,max_col=14,values_only=True): print('  ',[str(x)[:28] for x in r if x is not None])
