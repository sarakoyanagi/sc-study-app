import pypdfium2 as pdfium
for name in ['pdfs/r05a/2023r05a_koudo_am1_qs.pdf','pdfs/r05a/2023r05a_sc_am2_qs.pdf']:
    pdf = pdfium.PdfDocument(name)
    print(name, len(pdf))
