"""Recorta los paneles de las publicaciones conservando sus trazos vectoriales.
python extraer_figuras.py fukuda.pdf zhou.pdf
Las coordenadas son puntos PDF desde la esquina superior izquierda.
"""
from pathlib import Path
import argparse
import hashlib
import pymupdf as pdf

DEST = Path(__file__).resolve().parents[1] / "figuras"
FUKUDA = [
    (7, (71, 114, 294, 330.3), "fig1_asimetria"),
    (7, (305, 115, 530, 335), "fig2_regiones"),
    (8, (77, 99, 530, 328), "fig3_cenital"),
    (8, (307, 214, 530, 328), "fig3_mu"),
    (9, (73, 115, 304, 340), "fig4_LE"),
]
ZHOU = [(7, (64, 411, 547, 644), "zhou_fig3")]

def incrustar_simbolos(doc):
    """El original usa Symbol sin incrustar. Fijar sus glifos para el proyector.

    Se preservan los códigos de la fuente original, incluidas las diferencias
    G, L e Y declaradas en su diccionario Encoding. La fuente CFF es la que
    usa MuPDF para el tipo básico Symbol. No se redibujan los datos.
    """
    simbolos = {68: ("Delta",612), 71: ("greater",549), 76: ("less",549),
                81: ("Theta",741), 89: ("percent",833), 109: ("mu",576),
                110: ("nu",521), 113: ("theta",521), 116: ("tau",439)}
    for ref, ext, _, nombre, *_ in doc[0].get_fonts(full=True):
        if nombre != "Symbol" or ext != "n/a":
            continue
        cff = doc.get_new_xref()
        doc.update_object(cff, "<< /Subtype /Type1C >>")
        doc.update_stream(cff, pdf.Font("symb").buffer)
        descriptor = doc.get_new_xref()
        doc.update_object(descriptor, f"""<< /Type /FontDescriptor
            /FontName /StandardSymbolsPS /Flags 4 /FontBBox [-180 -293 1090 1010]
            /Ascent 1010 /Descent -293 /ItalicAngle 0 /CapHeight 673
            /StemV 85 /FontFile3 {cff} 0 R >>""")
        encoding = " ".join(f"{n} /{glyph}" for n,(glyph,_) in simbolos.items())
        widths = " ".join(str(simbolos.get(i,("",0))[1]) for i in range(68,117))
        doc.update_object(ref, f"""<< /Type /Font /Subtype /Type1
            /BaseFont /StandardSymbolsPS /FontDescriptor {descriptor} 0 R
            /FirstChar 68 /LastChar 116 /Widths [{widths}]
            /Encoding << /Type /Encoding /Differences [{encoding}] >> >>""")

def extraer(archivo, cortes):
    for pag, limites, nombre in cortes:
        with pdf.open(archivo) as doc:
            caja = pdf.Rect(limites)
            # Eliminar los textos fuera del panel también de la capa de búsqueda.
            doc[pag - 1].clip_to_rect(caja)
            with pdf.open() as salida:
                page = salida.new_page(width=caja.width, height=caja.height)
                page.show_pdf_page(page.rect, doc, pag - 1, clip=caja)
                incrustar_simbolos(salida)
                salida.save(DEST / (nombre + ".pdf"), deflate=True, garbage=4)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fukuda", type=Path)
    parser.add_argument("zhou", type=Path)
    args = parser.parse_args()
    with pdf.open(args.fukuda) as doc:
        assert len(doc) == 9 and "FIG. 1." in doc[6].get_text()
        assert all(tuple(p.rect) == (0, 0, 612, 792) for p in doc)
    assert hashlib.sha256(args.zhou.read_bytes()).hexdigest() == (
        "14ddb72d94e18b8836871f34078f2f6328d7750890a5b8bd3c337d301916a466")
    extraer(args.fukuda, FUKUDA)
    extraer(args.zhou, ZHOU)
