import importlib,sys
print(sys.version)
for m in 'pandas numpy statsmodels scipy openpyxl xlrd fitz pdfplumber pypdf PyPDF2 pdfminer lxml bs4 trafilatura playwright linearmodels camelot tabula pytesseract docx requests curl_cffi'.split():
    try: x=importlib.import_module(m); print(m,getattr(x,'__version__','ok'))
    except Exception as e: print(m,'-',type(e).__name__)
