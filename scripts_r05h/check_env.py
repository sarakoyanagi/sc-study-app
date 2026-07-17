import pypdfium2
import pdfplumber
print("pypdfium2 ok")
print("pdfplumber ok")

d = pypdfium2.PdfDocument('pdfs/r05h/2023r05h_koudo_am1_qs.pdf')
print('am1 qs pages', len(d))
d2 = pypdfium2.PdfDocument('pdfs/r05h/2023r05h_sc_am2_qs.pdf')
print('am2 qs pages', len(d2))
d3 = pypdfium2.PdfDocument('pdfs/r05h/2023r05h_koudo_am1_ans.pdf')
print('am1 ans pages', len(d3))
d4 = pypdfium2.PdfDocument('pdfs/r05h/2023r05h_sc_am2_ans.pdf')
print('am2 ans pages', len(d4))
