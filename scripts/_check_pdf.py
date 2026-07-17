import pypdfium2 as pdfium
for f in ['pdfs/r04h/2022r04h_koudo_am1_qs.pdf','pdfs/r04h/2022r04h_koudo_am1_ans.pdf','pdfs/r04h/2022r04h_sc_am2_qs.pdf','pdfs/r04h/2022r04h_sc_am2_ans.pdf']:
    pdf = pdfium.PdfDocument(f)
    print(f, len(pdf))
