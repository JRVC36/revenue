"""Check DOCX export verification without network access or external packages."""
from __future__ import annotations

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
spec = importlib.util.spec_from_file_location("verify_google_doc_export", ROOT / "tools/verify_google_doc_export.py")
verifier = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(verifier)

NAMESPACE = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
STYLES = f'''<w:styles xmlns:w="{NAMESPACE}">
  <w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Georgia" w:hAnsi="Georgia" w:eastAsia="Georgia" w:cs="Georgia"/></w:rPr></w:rPrDefault></w:docDefaults>
  <w:style w:type="paragraph" w:styleId="Normal" w:default="1"><w:name w:val="normal"/></w:style>
  <w:style w:type="paragraph" w:styleId="Emphasis"><w:basedOn w:val="Normal"/><w:rPr><w:i/></w:rPr></w:style>
</w:styles>'''


def document(paragraphs: str) -> str:
    return f'<w:document xmlns:w="{NAMESPACE}"><w:body>{paragraphs}<w:sectPr/></w:body></w:document>'


class GoogleExportTests(unittest.TestCase):
    def export(self, xml: str, styles: str = STYLES) -> Path:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        path = Path(temporary.name) / "sample.docx"
        with ZipFile(path, "w") as archive:
            archive.writestr("word/document.xml", xml)
            archive.writestr("word/styles.xml", styles)
        return path

    def test_extracts_visible_text_and_character_level_italics(self):
        xml = document('''<w:p><w:r><w:t>Plain </w:t></w:r>
          <w:r><w:rPr><w:i w:val="1"/></w:rPr><w:t>emphasis</w:t></w:r></w:p>''')
        result = verifier.docx_paragraphs(self.export(xml))
        self.assertEqual(result, [("Plain emphasis", (False,) * 6 + (True,) * 8)])
        self.assertEqual(verifier.source_block("Plain *emphasis*"), result[0])
        self.assertEqual(verifier.source_block("---"), ("* * *", (False,) * 5))

    def test_inherited_italic_can_be_overridden_on_a_run(self):
        xml = document('''<w:p><w:pPr><w:pStyle w:val="Emphasis"/></w:pPr>
          <w:r><w:t>yes</w:t></w:r><w:r><w:rPr><w:i w:val="0"/></w:rPr><w:t>no</w:t></w:r></w:p>''')
        self.assertEqual(verifier.docx_paragraphs(self.export(xml)), [("yesno", (True,) * 3 + (False,) * 2)])

    def test_bad_font_and_unhandled_run_content_fail_closed(self):
        plain = document('<w:p><w:r><w:t>text</w:t></w:r></w:p>')
        with self.assertRaisesRegex(ValueError, "font"):
            verifier.docx_paragraphs(self.export(plain, STYLES.replace("Georgia", "Arial")))
        with self.assertRaisesRegex(ValueError, "Unsupported DOCX run"):
            verifier.docx_paragraphs(self.export(document('<w:p><w:r><w:tab/></w:r></w:p>')))
        with self.assertRaisesRegex(ValueError, "character-style"):
            verifier.docx_paragraphs(self.export(document('<w:p><w:r><w:rPr><w:rStyle w:val="X"/></w:rPr><w:t>text</w:t></w:r></w:p>')))
        equation = '<w:p><m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"><m:r><m:t>1</m:t></m:r></m:oMath></w:p>'
        with self.assertRaisesRegex(ValueError, "equation"):
            verifier.docx_paragraphs(self.export(document(equation)))

    def test_detects_emphasis_paragraph_and_text_changes(self):
        expected = [("A", (True,)), ("B", (False,))]
        verifier.compare(expected, expected, "sample")
        for bad in [[("A", (False,)), ("B", (False,))], [("AB", (True, False))],
                    [("A", (True,)), ("C", (False,))]]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                verifier.compare(expected, bad, "sample")

    def test_preserved_source_can_be_selected_separately_from_current_work(self):
        snapshot = ROOT / "snapshots/pre-editorial-revisions/manuscript"
        original = verifier.source_paragraphs(snapshot)
        revised = verifier.source_paragraphs()
        self.assertNotEqual(original, revised)
        title = "Chapter 1: " + verifier.source.load_chapters(snapshot)[0]["title"]
        sample = [("preface", ()), ("act", ()), (title, ())]
        self.assertEqual(verifier.chapter_section(sample, snapshot), sample[1:])
        with self.assertRaises(ValueError):
            verifier.source_paragraphs(ROOT / "missing-chapters")

    def test_first_chapter_must_be_unique(self):
        title = "Chapter 1: " + verifier.source.load_chapters()[0]["title"]
        with self.assertRaisesRegex(ValueError, "uniquely"):
            verifier.chapter_section([("preface", ()), (title, ()), (title, ())])
        self.assertEqual(verifier.chapter_section([("preface", ()), ("act", ()), (title, ())]),
                         [("act", ()), (title, ())])


if __name__ == "__main__":
    unittest.main()
