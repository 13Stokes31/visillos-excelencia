"""Pruebas de paginación con Typst y pdftotext (Poppler)."""

import subprocess
import unittest
from pathlib import Path


def paginas(opciones="", cuerpo="= Uno\nTexto.\n= Dos\nTexto."):
    fuente = f'''#import "lib.typ": proyecto
#show: proyecto.with({opciones})
{cuerpo}
'''
    pdf = subprocess.check_output(
        ["typst", "compile", "-", "-"],
        input=fuente.encode(),
        cwd=Path(__file__).resolve().parents[1],
    )
    texto = subprocess.check_output(["pdftotext", "-layout", "-", "-"], input=pdf)
    return [p.strip() for p in texto.decode().split("\f")[:-1]]


class Paginacion(unittest.TestCase):
    def test_libro(self):
        portada, blanco, indice, reverso, uno, separacion, dos = paginas()
        self.assertTrue(portada)
        self.assertEqual((blanco, reverso, separacion), ("", "", ""))
        self.assertTrue(indice.startswith("Índice"))
        self.assertEqual(indice.split()[-1], "I")
        self.assertTrue(uno.startswith("1. Uno"))
        self.assertEqual(uno.split()[-1], "1")
        self.assertTrue(dos.startswith("2. Dos"))
        self.assertEqual(dos.split()[-1], "3")

    def test_seguidos(self):
        doc = paginas("salto-de-pagina-en-capitulo: false, resumen: [Resumen breve.]")
        self.assertEqual(len(doc), 7)
        self.assertEqual(doc[1::2], ["", "", ""])
        self.assertEqual(doc[2].split()[-1], "I")
        self.assertEqual(doc[4].split()[-1], "III")
        self.assertIn("1. Uno", doc[6])
        self.assertIn("2. Dos", doc[6])
        self.assertEqual(doc[6].split()[-1], "1")

    def test_una_cara(self):
        for salto, total in [("true", 4), ("false", 3)]:
            doc = paginas(f"doble-cara: false, salto-de-pagina-en-capitulo: {salto}")
            self.assertEqual(len(doc), total)
            self.assertTrue(all(doc))
            self.assertIn("2. Dos", doc[-1])

    def test_firmas(self):
        doc = paginas("carta-tutor: true, declaracion-integridad: true", "= Uno\nTexto.")
        self.assertEqual(len(doc), 9)
        self.assertEqual(doc[5], "")
        self.assertIn("visto bueno", doc[6].lower())
        self.assertEqual(doc[7], "")
        self.assertIn("integridad", doc[8].lower())


if __name__ == "__main__":
    unittest.main()
