"""Helper metadata Word/PDF deskriptif standar untuk berkas Tugas Akhir."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import zipfile
from dataclasses import dataclass
from pathlib import Path
from xml.dom import minidom

CP_NS = "http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
DC_NS = "http://purl.org/dc/elements/1.1/"
APP_NS = "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"

REPO_ROOT = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class DocumentMetadata:
    title: str
    subject: str
    author: str
    last_modified_by: str
    keywords: str
    category: str
    description: str
    company: str


PROPOSAL_METADATA = DocumentMetadata(
    title="Ringkasan Usulan Judul Tugas Akhir - Wan Mirza Dhani (240101020194)",
    subject="Usulan Topik Tugas Akhir Prototype - PJJ Sistem Informasi UNSIA",
    author="Wan Mirza Dhani",
    last_modified_by="Wan Mirza Dhani",
    keywords=(
        "Phishing WhatsApp, Direktorat Jenderal Pajak, Support Vector Machine, "
        "LinearSVC, Random Forest, TF-IDF, NLP, Tugas Akhir UNSIA"
    ),
    category="Usulan Judul Tugas Akhir",
    description=(
        "Ringkasan usulan topik Tugas Akhir Prototype Program Studi PJJ Sistem Informasi "
        "Universitas Siber Asia oleh Wan Mirza Dhani (NIM 240101020194)."
    ),
    company="Universitas Siber Asia",
)

NASKAH_TA_METADATA = DocumentMetadata(
    title=(
        "Komparasi Algoritma Support Vector Machine dan Random Forest dalam "
        "Deteksi Pesan Phishing WhatsApp Mengatasnamakan Otoritas Perpajakan"
    ),
    subject="Naskah Tugas Akhir Prototype - PJJ Sistem Informasi UNSIA",
    author="Wan Mirza Dhani",
    last_modified_by="Wan Mirza Dhani",
    keywords=(
        "Phishing, WhatsApp, Otoritas Perpajakan, Direktorat Jenderal Pajak, "
        "Support Vector Machine, LinearSVC, Random Forest, TF-IDF, Klasifikasi Teks"
    ),
    category="Naskah Tugas Akhir",
    description=(
        "Naskah Tugas Akhir Prototype Program Studi PJJ Sistem Informasi "
        "Universitas Siber Asia oleh Wan Mirza Dhani (NIM 240101020194)."
    ),
    company="Universitas Siber Asia",
)


def _set_xml_element_text(
    dom: minidom.Document,
    ns: str,
    local_name: str,
    qualified_name: str,
    value: str,
) -> None:
    matches = dom.documentElement.getElementsByTagNameNS(ns, local_name)
    if matches:
        elem = matches[0]
    else:
        elem = dom.createElementNS(ns, qualified_name)
        dom.documentElement.appendChild(elem)
    while elem.firstChild is not None:
        elem.removeChild(elem.firstChild)
    if value:
        elem.appendChild(dom.createTextNode(value))


def patch_docx_metadata(
    docx_path: Path,
    meta: DocumentMetadata,
    stats: dict[str, int] | None = None,
) -> None:
    """Perbarui properti deskriptif standar core.xml dan statistik Word pada app.xml."""
    with zipfile.ZipFile(docx_path, "r") as zin:
        entries = [(info, zin.read(info.filename)) for info in zin.infolist()]

    updated_entries: list[tuple[zipfile.ZipInfo, bytes]] = []
    for info, raw in entries:
        if info.filename == "docProps/core.xml":
            dom = minidom.parseString(raw)
            _set_xml_element_text(dom, DC_NS, "title", "dc:title", meta.title)
            _set_xml_element_text(dom, DC_NS, "subject", "dc:subject", meta.subject)
            _set_xml_element_text(dom, DC_NS, "creator", "dc:creator", meta.author)
            _set_xml_element_text(dom, CP_NS, "keywords", "cp:keywords", meta.keywords)
            _set_xml_element_text(dom, DC_NS, "description", "dc:description", meta.description)
            _set_xml_element_text(
                dom, CP_NS, "lastModifiedBy", "cp:lastModifiedBy", meta.last_modified_by
            )
            _set_xml_element_text(dom, CP_NS, "category", "cp:category", meta.category)
            raw = dom.toxml(encoding="utf-8")
        elif info.filename == "docProps/app.xml":
            dom = minidom.parseString(raw)
            _set_xml_element_text(dom, APP_NS, "Company", "Company", meta.company)
            if stats:
                for tag, val in stats.items():
                    _set_xml_element_text(dom, APP_NS, tag, tag, str(val))
            raw = dom.toxml(encoding="utf-8")
        updated_entries.append((info, raw))

    with tempfile.NamedTemporaryFile(
        dir=docx_path.parent, suffix=".docx", delete=False
    ) as tmp:
        tmp_path = Path(tmp.name)

    try:
        with zipfile.ZipFile(tmp_path, "w", compression=zipfile.ZIP_DEFLATED) as zout:
            for info, data in updated_entries:
                new_info = zipfile.ZipInfo(info.filename, date_time=info.date_time)
                new_info.compress_type = info.compress_type
                new_info.external_attr = info.external_attr
                zout.writestr(new_info, data)
        shutil.move(str(tmp_path), str(docx_path))
    finally:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)


def export_docx_to_pdf_via_word(
    docx_path: Path, pdf_path: Path | None = None, refresh_toc: bool = False
) -> tuple[Path, dict[str, int]]:
    """Simpan .docx dan ekspor .pdf langsung melalui Microsoft Word COM."""
    abs_docx = docx_path.resolve()
    abs_pdf = (pdf_path or docx_path.with_suffix(".pdf")).resolve()
    abs_pdf.parent.mkdir(parents=True, exist_ok=True)

    ps_docx = str(abs_docx).replace("'", "''")
    ps_pdf = str(abs_pdf).replace("'", "''")
    toc_block = (
        """
    foreach ($toc in $doc.TablesOfContents) {
        $toc.Update() | Out-Null
    }
    """
        if refresh_toc
        else ""
    )

    ps_script = f"""
$ErrorActionPreference = 'Stop'
$word = $null
$doc = $null
try {{
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $doc = $word.Documents.Open('{ps_docx}')
    {toc_block}
    $doc.Repaginate()
    $stats = @(
        $doc.ComputeStatistics(2),
        $doc.ComputeStatistics(0),
        $doc.ComputeStatistics(3),
        $doc.ComputeStatistics(1),
        $doc.ComputeStatistics(4),
        $doc.ComputeStatistics(5)
    ) -join ','
    $doc.Save()
    $doc.ExportAsFixedFormat('{ps_pdf}', 17, $false, 0, 0, 1, 1, 0, $true, $true, 1, $true, $true, $false)
    Write-Output "WORD_STATS:$stats"
}} finally {{
    if ($doc -ne $null) {{ $doc.Close([ref]$false) | Out-Null }}
    if ($word -ne $null) {{ $word.Quit([ref]$false) | Out-Null }}
}}
"""
    res = subprocess.run(
        ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps_script],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if res.returncode != 0:
        raise RuntimeError(
            f"Gagal ekspor Word COM untuk {abs_docx.name}: {res.stderr or res.stdout}"
        )

    stats: dict[str, int] = {}
    keys = (
        "Pages",
        "Words",
        "Characters",
        "Lines",
        "Paragraphs",
        "CharactersWithSpaces",
    )
    for line in res.stdout.splitlines():
        if line.startswith("WORD_STATS:"):
            vals = [int(v.strip()) for v in line.removeprefix("WORD_STATS:").split(",")]
            stats = dict(zip(keys, vals, strict=True))
            break
    return abs_pdf, stats


def finalize_docx_and_pdf(
    docx_path: Path,
    meta: DocumentMetadata,
    pdf_path: Path | None = None,
    refresh_toc: bool = False,
) -> Path:
    """Isi properti deskriptif standar, ekspor PDF lewat Word COM, lalu simpan statistik Word."""
    patch_docx_metadata(docx_path, meta)
    out_pdf, word_stats = export_docx_to_pdf_via_word(
        docx_path, pdf_path=pdf_path, refresh_toc=refresh_toc
    )
    patch_docx_metadata(docx_path, meta, stats=word_stats)
    return out_pdf


def main() -> None:
    naskah_docx = (
        REPO_ROOT
        / "06-naskah-ta"
        / "docx"
        / "07-naskah-lengkap"
        / "naskah-lengkap-tugas-akhir-ta-unsia.docx"
    )
    naskah_pdf = finalize_docx_and_pdf(
        naskah_docx, NASKAH_TA_METADATA, refresh_toc=True
    )
    print("Naskah PDF updated:", naskah_pdf)


if __name__ == "__main__":
    main()
