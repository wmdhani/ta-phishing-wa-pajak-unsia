"""Pembangun 4 bagan Tugas Akhir UNSIA (HTML/SVG) dan konversi PNG resolusi tinggi."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
ASSET_DIR = ROOT_DIR / "06-naskah-ta" / "aset-gambar"
CHROME_CANDIDATES = (
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
)

SVG_SHELL = """<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <title>{title}</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: #ffffff;
      font-family: "Segoe UI", "Inter", -apple-system, BlinkMacSystemFont, sans-serif;
    }}
    svg {{ display: block; width: {vb_w}px; height: {vb_h}px; background: #ffffff; }}
  </style>
</head>
<body>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vb_w} {vb_h}" width="{vb_w}" height="{vb_h}" role="img" aria-labelledby="t1 d1">
  <title id="t1">{title}</title>
  <desc id="d1">{desc}</desc>
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="#475569" />
    </marker>
    <marker id="arrow-link" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="#1d4ed8" />
    </marker>
    <marker id="arrow-accent" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="#c2410c" />
    </marker>
  </defs>
  <rect x="0" y="0" width="{vb_w}" height="{vb_h}" fill="#ffffff" />
{body}
</svg>
</body>
</html>
"""


def _diagram_1_1_body() -> str:
    # 3x2 zig-zag grid: 1 -> 2 -> 3 -> down to 4 -> 5 -> 6
    # viewBox 800 x 344, all coords on 4px grid
    return """  <!-- Baris atas konektor: 1->2, 2->3, 3->4 -->
  <line x1="248" y1="80" x2="276" y2="80" stroke="#475569" stroke-width="2" marker-end="url(#arrow)" />
  <line x1="516" y1="80" x2="544" y2="80" stroke="#475569" stroke-width="2" marker-end="url(#arrow)" />
  <line x1="664" y1="148" x2="664" y2="192" stroke="#475569" stroke-width="2" marker-end="url(#arrow)" />
  <!-- Baris bawah konektor: 4->5, 5->6 -->
  <line x1="544" y1="264" x2="516" y2="264" stroke="#475569" stroke-width="2" marker-end="url(#arrow)" />
  <line x1="276" y1="264" x2="248" y2="264" stroke="#c2410c" stroke-width="2.2" marker-end="url(#arrow-accent)" />

  <!-- Kotak 1 -->
  <rect x="16" y="16" width="232" height="132" rx="8" fill="#ffffff" stroke="#1e293b" stroke-width="1.6" />
  <rect x="16" y="16" width="232" height="36" rx="8" fill="#0f3d75" />
  <rect x="16" y="44" width="232" height="8" fill="#0f3d75" />
  <text x="132" y="40" text-anchor="middle" fill="#ffffff" font-size="14" font-weight="700">1. Kurasi Korpus Publik</text>
  <text x="132" y="80" text-anchor="middle" fill="#1e293b" font-size="13">904 SMS Umum &amp; 260 Pajak</text>
  <text x="132" y="102" text-anchor="middle" fill="#475569" font-size="12.2">(65 dari 68 arsip 2021–2026)</text>
  <text x="132" y="126" text-anchor="middle" fill="#1d4ed8" font-size="12.5" font-weight="600">Total Induk: 1.164 baris</text>

  <!-- Kotak 2 -->
  <rect x="280" y="16" width="236" height="132" rx="8" fill="#ffffff" stroke="#1e293b" stroke-width="1.6" />
  <rect x="280" y="16" width="236" height="36" rx="8" fill="#0f3d75" />
  <rect x="280" y="44" width="236" height="8" fill="#0f3d75" />
  <text x="398" y="40" text-anchor="middle" fill="#ffffff" font-size="14" font-weight="700">2. Praproses Teks</text>
  <text x="398" y="80" text-anchor="middle" fill="#1e293b" font-size="13">Case folding &amp; token entitas</text>
  <text x="398" y="102" text-anchor="middle" fill="#475569" font-size="12.2">(token_apk &amp; token_url)</text>
  <text x="398" y="126" text-anchor="middle" fill="#475569" font-size="12.2">Stopword &amp; Stemming Sastrawi</text>

  <!-- Kotak 3 -->
  <rect x="548" y="16" width="236" height="132" rx="8" fill="#ffffff" stroke="#1e293b" stroke-width="1.6" />
  <rect x="548" y="16" width="236" height="36" rx="8" fill="#0f3d75" />
  <rect x="548" y="44" width="236" height="8" fill="#0f3d75" />
  <text x="666" y="40" text-anchor="middle" fill="#ffffff" font-size="14" font-weight="700">3. TF-IDF &amp; Partisi Data</text>
  <text x="666" y="80" text-anchor="middle" fill="#1e293b" font-size="13">Deduplikasi: 1.159 teks unik</text>
  <text x="666" y="102" text-anchor="middle" fill="#475569" font-size="12.2">TF-IDF (1, 2) maks. 3.000 fitur</text>
  <text x="666" y="126" text-anchor="middle" fill="#1d4ed8" font-size="12.5" font-weight="600">Split 80:20 (927 latih : 232 uji)</text>

  <!-- Kotak 4 -->
  <rect x="548" y="196" width="236" height="132" rx="8" fill="#ffffff" stroke="#1e293b" stroke-width="1.6" />
  <rect x="548" y="196" width="236" height="36" rx="8" fill="#0f3d75" />
  <rect x="548" y="224" width="236" height="8" fill="#0f3d75" />
  <text x="666" y="220" text-anchor="middle" fill="#ffffff" font-size="14" font-weight="700">4. Pelatihan &amp; Tuning</text>
  <text x="666" y="260" text-anchor="middle" fill="#1e293b" font-size="13">LinearSVC (C=2,0) &amp; Platt</text>
  <text x="666" y="282" text-anchor="middle" fill="#475569" font-size="12.2">vs Random Forest (100 pohon)</text>
  <text x="666" y="306" text-anchor="middle" fill="#475569" font-size="12.2">GridSearch 36 kandidat 10-Fold CV</text>

  <!-- Kotak 5 -->
  <rect x="280" y="196" width="236" height="132" rx="8" fill="#ffffff" stroke="#1e293b" stroke-width="1.6" />
  <rect x="280" y="196" width="236" height="36" rx="8" fill="#0f3d75" />
  <rect x="280" y="224" width="236" height="8" fill="#0f3d75" />
  <text x="398" y="220" text-anchor="middle" fill="#ffffff" font-size="14" font-weight="700">5. Evaluasi Komparatif</text>
  <text x="398" y="260" text-anchor="middle" fill="#1e293b" font-size="13">Matriks Konfusi, ROC/PR, Brier</text>
  <text x="398" y="282" text-anchor="middle" fill="#475569" font-size="12.2">6 Uji Ablation &amp; Kontrol (n=45)</text>
  <text x="398" y="306" text-anchor="middle" fill="#475569" font-size="12.2">Uji Eksternal &amp; Analisis SHAP</text>

  <!-- Kotak 6 (Focal Accent) -->
  <rect x="16" y="196" width="232" height="132" rx="8" fill="rgba(194,65,12,0.06)" stroke="#c2410c" stroke-width="1.8" />
  <rect x="16" y="196" width="232" height="36" rx="8" fill="#c2410c" />
  <rect x="16" y="224" width="232" height="8" fill="#c2410c" />
  <text x="132" y="220" text-anchor="middle" fill="#ffffff" font-size="14" font-weight="700">6. Prototipe TKT Level 6</text>
  <text x="132" y="260" text-anchor="middle" fill="#1e293b" font-size="12.8">REST API &amp; Web Cek Pesan Pajak</text>
  <text x="132" y="282" text-anchor="middle" fill="#475569" font-size="12.2">Ekstensi WhatsApp Web (MV3)</text>
  <text x="132" y="306" text-anchor="middle" fill="#c2410c" font-size="12.2" font-weight="600">Whitelist DJP &amp; Alasan Awam</text>"""


def _diagram_2_1_body() -> str:
    # 3-zone vertical experimental flowchart, viewBox 824 x 620, all coords on 4px grid
    return """  <!-- Zona 1 -->
  <rect x="16" y="16" width="792" height="148" rx="8" fill="rgba(15,23,42,0.025)" stroke="rgba(15,23,42,0.14)" stroke-width="1" />
  <text x="28" y="36" fill="#475569" font-size="11" font-weight="700" letter-spacing="0.8" font-family="'Consolas','Courier New',monospace">ZONA 1 · KURASI DATA, PRAPROSES TEKS, &amp; PARTISI TERSTRATIFIKASI</text>

  <!-- Zona 2 -->
  <rect x="16" y="216" width="680" height="144" rx="8" fill="rgba(29,78,216,0.035)" stroke="rgba(29,78,216,0.18)" stroke-width="1" />

  <!-- Zona 3 -->
  <rect x="16" y="404" width="680" height="144" rx="8" fill="rgba(194,65,12,0.03)" stroke="rgba(194,65,12,0.18)" stroke-width="1" />

  <!-- Konektor Zona 1 -->
  <line x1="260" y1="96" x2="292" y2="96" stroke="#475569" stroke-width="1.8" marker-end="url(#arrow)" />
  <line x1="532" y1="96" x2="564" y2="96" stroke="#475569" stroke-width="1.8" marker-end="url(#arrow)" />

  <!-- Tahap C -> Tahap D (927 latih) -->
  <path d="M 616 144 V 168 Q 616 176 608 176 H 348 Q 340 176 340 184 V 248" fill="none" stroke="#475569" stroke-width="1.8" marker-end="url(#arrow)" />
  <!-- Tahap C -> Jalur Kontrol (712 SMS umum) -->
  <path d="M 672 144 V 192 Q 672 200 664 200 H 536 Q 528 200 528 208 V 248" fill="none" stroke="#1d4ed8" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#arrow-link)" />
  <!-- Tahap C -> Tahap E (232 uji & eksternal via jalur kanan luar) -->
  <path d="M 756 144 V 556 Q 756 564 748 564 H 218 Q 210 564 210 556 V 536" fill="none" stroke="#1d4ed8" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#arrow-link)" />

  <!-- Tahap D -> Tahap E (MODEL PLATT) -->
  <line x1="316" y1="344" x2="316" y2="432" stroke="#475569" stroke-width="1.8" marker-end="url(#arrow)" />
  <!-- Jalur Kontrol -> Tahap E (MODEL KONTROL) -->
  <path d="M 528 344 V 376 Q 528 384 520 384 H 376 Q 368 384 368 392 V 432" fill="none" stroke="#1d4ed8" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#arrow-link)" />
  <!-- Tahap E -> Tahap F -->
  <line x1="396" y1="484" x2="436" y2="484" stroke="#c2410c" stroke-width="2" marker-end="url(#arrow-accent)" />

  <!-- Label Zona -->
  <rect x="24" y="224" width="268" height="16" rx="2" fill="#f7f9fd" />
  <text x="28" y="236" fill="#1d4ed8" font-size="11" font-weight="700" letter-spacing="0.6" font-family="'Consolas','Courier New',monospace">ZONA 2 · MODEL &amp; KONTROL BIAS</text>

  <rect x="24" y="412" width="268" height="16" rx="2" fill="#fdf8f6" />
  <text x="28" y="424" fill="#c2410c" font-size="11" font-weight="700" letter-spacing="0.6" font-family="'Consolas','Courier New',monospace">ZONA 3 · EVALUASI &amp; TKT 6</text>

  <!-- Label Konektor dengan Mask Putih (bersih dari siku panah) -->
  <rect x="432" y="168" width="92" height="16" rx="2" fill="#ffffff" />
  <text x="478" y="180" text-anchor="middle" fill="#475569" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">927 LATIH</text>

  <rect x="544" y="192" width="104" height="16" rx="2" fill="#ffffff" />
  <text x="596" y="204" text-anchor="middle" fill="#1d4ed8" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">712 SMS UMUM</text>

  <rect x="702" y="288" width="108" height="16" rx="2" fill="#ffffff" />
  <text x="756" y="300" text-anchor="middle" fill="#1d4ed8" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">232 UJI &amp; EKS.</text>

  <rect x="196" y="374" width="112" height="16" rx="2" fill="#ffffff" />
  <text x="252" y="386" text-anchor="middle" fill="#475569" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">MODEL PLATT</text>

  <rect x="394" y="374" width="116" height="16" rx="2" fill="#ffffff" />
  <text x="452" y="386" text-anchor="middle" fill="#1d4ed8" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">MODEL KONTROL</text>

  <!-- Kotak A -->
  <rect x="28" y="48" width="232" height="96" rx="6" fill="#ffffff" stroke="#1e293b" stroke-width="1.4" />
  <text x="40" y="70" fill="#475569" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">TAHAP A · KORPUS</text>
  <text x="40" y="92" fill="#0f172a" font-size="14" font-weight="700">Himpun Korpus Seimbang</text>
  <text x="40" y="114" fill="#334155" font-size="12">260 pajak + 904 SMS = 1.164</text>
  <text x="40" y="132" fill="#475569" font-size="11.5">+3.091 eks. (dedup = 2.521)</text>

  <!-- Kotak B -->
  <rect x="296" y="48" width="236" height="96" rx="6" fill="#ffffff" stroke="#1e293b" stroke-width="1.4" />
  <text x="308" y="70" fill="#475569" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">TAHAP B · PRAPROSES</text>
  <text x="308" y="92" fill="#0f172a" font-size="14" font-weight="700">Normalisasi Teks Lokal</text>
  <text x="308" y="114" fill="#334155" font-size="11.8">Encoding token_apk &amp; token_url</text>
  <text x="308" y="132" fill="#475569" font-size="11.5">Stopword &amp; Stemming Sastrawi</text>

  <!-- Kotak C -->
  <rect x="568" y="48" width="228" height="96" rx="6" fill="#ffffff" stroke="#1e293b" stroke-width="1.4" />
  <text x="580" y="70" fill="#475569" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">TAHAP C · SPLIT 80:20</text>
  <text x="580" y="92" fill="#0f172a" font-size="14" font-weight="700">Deduplikasi &amp; Partisi</text>
  <text x="580" y="114" fill="#334155" font-size="12">1.159 unik (927 : 232)</text>
  <text x="580" y="132" fill="#475569" font-size="11.5">Korpus perluasan = 2.519 unik</text>

  <!-- Kotak D -->
  <rect x="28" y="252" width="340" height="92" rx="6" fill="#ffffff" stroke="#1e293b" stroke-width="1.4" />
  <text x="40" y="272" fill="#1d4ed8" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">TAHAP D · TUNING &amp; KALIBRASI</text>
  <text x="40" y="294" fill="#0f172a" font-size="14" font-weight="700">GridSearch 10-Fold CV + Platt</text>
  <text x="40" y="314" fill="#334155" font-size="12">TF-IDF (1, 2) maks. 3.000; 36 kandidat model</text>
  <text x="40" y="332" fill="#475569" font-size="11.8">Kalibrasi sigmoid 5-fold (LinearSVC C=2,0)</text>

  <!-- Kotak Kontrol -->
  <rect x="392" y="252" width="292" height="92" rx="6" fill="#ffffff" stroke="#1d4ed8" stroke-width="1.4" />
  <text x="404" y="272" fill="#1d4ed8" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">JALUR KONTROL · RUMUSAN (b)</text>
  <text x="404" y="294" fill="#0f172a" font-size="14" font-weight="700">Latih Tanpa Korpus Pajak</text>
  <text x="404" y="314" fill="#334155" font-size="12">Dilatih hanya 712 SMS umum</text>
  <text x="404" y="332" fill="#475569" font-size="11.8">Pembanding bias di n = 45 pajak</text>

  <!-- Kotak E -->
  <rect x="28" y="436" width="368" height="96" rx="6" fill="#ffffff" stroke="#1e293b" stroke-width="1.4" />
  <text x="40" y="456" fill="#475569" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">TAHAP E · EVALUASI &amp; XAI</text>
  <text x="40" y="478" fill="#0f172a" font-size="14" font-weight="700">Holdout, Ablation Study, &amp; Lintas Korpus</text>
  <text x="40" y="500" fill="#334155" font-size="12">Akurasi, F1, ROC/PR, Brier, &amp; 6 ablation</text>
  <text x="40" y="518" fill="#475569" font-size="11.8">Kontrol bias, 1.360 eksternal, bobot &amp; SHAP</text>

  <!-- Kotak F (Focal) -->
  <rect x="440" y="436" width="244" height="96" rx="6" fill="rgba(194,65,12,0.06)" stroke="#c2410c" stroke-width="1.8" />
  <text x="452" y="456" fill="#c2410c" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">TAHAP F · PROTOTIPE TKT 6</text>
  <text x="452" y="478" fill="#0f172a" font-size="14" font-weight="700">Layanan Web &amp; Ekstensi</text>
  <text x="452" y="500" fill="#334155" font-size="12">Bundel .joblib + API (&lt;100 ms)</text>
  <text x="452" y="518" fill="#c2410c" font-size="12" font-weight="600">Whitelist DJP &amp; alasan awam</text>

  <!-- Legenda -->
  <line x1="16" y1="584" x2="808" y2="584" stroke="#cbd5e1" stroke-width="1" />
  <text x="16" y="604" fill="#475569" font-size="11.5" font-weight="700">LEGENDA:</text>
  <line x1="92" y1="600" x2="128" y2="600" stroke="#475569" stroke-width="1.8" marker-end="url(#arrow)" />
  <text x="136" y="604" fill="#334155" font-size="12">Alur utama eksperimen</text>
  <line x1="316" y1="600" x2="352" y2="600" stroke="#1d4ed8" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#arrow-link)" />
  <text x="360" y="604" fill="#334155" font-size="12">Jalur kontrol &amp; partisi data uji</text>
  <line x1="580" y1="600" x2="616" y2="600" stroke="#c2410c" stroke-width="2" marker-end="url(#arrow-accent)" />
  <text x="624" y="604" fill="#334155" font-size="12">Keluaran model ke TKT 6</text>"""


def _diagram_3_1_body() -> str:
    # Architecture diagram: viewBox 800 x 548, all coords on 4px grid
    return """  <!-- Zona 1 -->
  <rect x="16" y="16" width="768" height="148" rx="8" fill="rgba(15,23,42,0.025)" stroke="rgba(15,23,42,0.14)" stroke-width="1" />
  <text x="28" y="36" fill="#475569" font-size="11" font-weight="700" letter-spacing="0.9" font-family="'Consolas','Courier New',monospace">ZONA 1 · KANAL PENGGUNA (TANPA PENYIMPANAN TEKS)</text>

  <!-- Zona 2 -->
  <rect x="16" y="196" width="768" height="232" rx="8" fill="rgba(29,78,216,0.035)" stroke="rgba(29,78,216,0.18)" stroke-width="1" />

  <!-- Zona 3 -->
  <rect x="16" y="460" width="768" height="72" rx="8" fill="rgba(194,65,12,0.03)" stroke="rgba(194,65,12,0.18)" stroke-width="1" />

  <!-- Konektor -->
  <line x1="316" y1="148" x2="316" y2="224" stroke="#1d4ed8" stroke-width="1.8" marker-end="url(#arrow-link)" />
  <rect x="232" y="170" width="168" height="16" rx="2" fill="#ffffff" />
  <text x="316" y="182" text-anchor="middle" fill="#1d4ed8" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">GET / &amp; POST /predict</text>

  <line x1="592" y1="148" x2="592" y2="224" stroke="#1d4ed8" stroke-width="1.8" marker-end="url(#arrow-link)" />
  <rect x="492" y="170" width="200" height="16" rx="2" fill="#ffffff" />
  <text x="592" y="182" text-anchor="middle" fill="#1d4ed8" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">Service Worker POST /predict</text>

  <!-- API -> 3 Modul Inferensi -->
  <line x1="400" y1="300" x2="400" y2="328" stroke="#475569" stroke-width="1.8" marker-end="url(#arrow)" />
  <path d="M 400 312 H 152 Q 144 312 144 320 V 328" fill="none" stroke="#475569" stroke-width="1.6" marker-end="url(#arrow)" />
  <path d="M 400 312 H 648 Q 656 312 656 320 V 328" fill="none" stroke="#475569" stroke-width="1.6" marker-end="url(#arrow)" />
  <rect x="336" y="304" width="128" height="14" rx="2" fill="#ffffff" />
  <text x="400" y="315" text-anchor="middle" fill="#1e293b" font-size="10.5" font-weight="700" font-family="'Consolas','Courier New',monospace">INFERENCE.PY</text>

  <!-- Model -> Modul 2 -->
  <line x1="400" y1="484" x2="400" y2="416" stroke="#c2410c" stroke-width="1.8" marker-end="url(#arrow-accent)" />
  <rect x="316" y="436" width="168" height="16" rx="2" fill="#ffffff" />
  <text x="400" y="448" text-anchor="middle" fill="#c2410c" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">MUAT MODEL JOBLIB</text>

  <rect x="24" y="204" width="272" height="16" rx="2" fill="#f7f9fd" />
  <text x="28" y="216" fill="#1d4ed8" font-size="11" font-weight="700" letter-spacing="0.6" font-family="'Consolas','Courier New',monospace">ZONA 2 · REST API &amp; INFERENSI</text>

  <rect x="24" y="466" width="344" height="16" rx="2" fill="#fdf8f6" />
  <text x="28" y="478" fill="#c2410c" font-size="10.6" font-weight="700" letter-spacing="0.6" font-family="'Consolas','Courier New',monospace">ZONA 3 · ARTEFAK MODEL OFFLINE (DIREKTORI ML/)</text>

  <!-- Node 1a: Web -->
  <rect x="28" y="48" width="360" height="100" rx="6" fill="#ffffff" stroke="#1e293b" stroke-width="1.4" />
  <text x="44" y="68" fill="#1d4ed8" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">APLIKASI WEB · APP/FRONTEND/</text>
  <text x="44" y="92" fill="#0f172a" font-size="14.5" font-weight="700">Antarmuka Web Cek Pesan Pajak</text>
  <text x="44" y="114" fill="#334155" font-size="12">Panel periksa pesan, sorotan bahaya interaktif,</text>
  <text x="44" y="134" fill="#475569" font-size="11.8">tab Web Resmi, Darurat .apk, &amp; Info Akademik</text>

  <!-- Node 1b: Ekstensi -->
  <rect x="412" y="48" width="360" height="100" rx="6" fill="#ffffff" stroke="#1e293b" stroke-width="1.4" />
  <text x="428" y="68" fill="#1d4ed8" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">EKSTENSI CHROME · MANIFEST V3 (V1.2.0)</text>
  <text x="428" y="92" fill="#0f172a" font-size="14.5" font-weight="700">Pelindung WhatsApp Web &amp; Popup</text>
  <text x="428" y="114" fill="#334155" font-size="12">Pemindai DOM pesan (&ge;8 kar., .apk, atau tautan)</text>
  <text x="428" y="134" fill="#475569" font-size="11.8">Menampilkan badge risiko langsung di chat</text>

  <!-- Node 2: FastAPI -->
  <rect x="28" y="228" width="744" height="72" rx="6" fill="#ffffff" stroke="#1d4ed8" stroke-width="1.5" />
  <text x="44" y="248" fill="#1d4ed8" font-size="11" font-weight="700" font-family="'Consolas','Courier New',monospace">REST API · FASTAPI 0.163.1 &amp; UVICORN 0.54.0 (KONTRAK V2.1.0)</text>
  <text x="44" y="270" fill="#0f172a" font-size="14.5" font-weight="700">Layanan Terpadu (app/backend/api.py)</text>
  <text x="44" y="290" fill="#334155" font-size="11.5">Endpoint: /predict, /predict/batch, /health, /simulasi-wa, /api/academic-summary · CORS, CSP, 60/mnt</text>

  <!-- Modul 1 -->
  <rect x="28" y="332" width="232" height="84" rx="6" fill="#ffffff" stroke="#1e293b" stroke-width="1.4" />
  <text x="40" y="352" fill="#475569" font-size="10.5" font-weight="700" font-family="'Consolas','Courier New',monospace">MODUL 1 · PRAPROSES</text>
  <text x="40" y="372" fill="#0f172a" font-size="13.5" font-weight="700">Normalisasi &amp; TF-IDF</text>
  <text x="40" y="392" fill="#334155" font-size="11.6">Stemming Sastrawi (cache 20rb)</text>
  <text x="40" y="408" fill="#475569" font-size="11.6">Encoding token_apk &amp; token_url</text>

  <!-- Modul 2 -->
  <rect x="280" y="332" width="240" height="84" rx="6" fill="#ffffff" stroke="#1e293b" stroke-width="1.4" />
  <text x="292" y="352" fill="#475569" font-size="10.5" font-weight="700" font-family="'Consolas','Courier New',monospace">MODUL 2 · KLASIFIKASI &amp; XAI</text>
  <text x="292" y="372" fill="#0f172a" font-size="13.5" font-weight="700">Skor Platt &amp; Alasan Awam</text>
  <text x="292" y="392" fill="#334155" font-size="11.6">Tingkat TINGGI / SEDANG / RENDAH</text>
  <text x="292" y="408" fill="#475569" font-size="11.6">Ekstraksi kata pemicu &amp; sorotan</text>

  <!-- Modul 3 (Focal) -->
  <rect x="540" y="332" width="232" height="84" rx="6" fill="rgba(194,65,12,0.06)" stroke="#c2410c" stroke-width="1.8" />
  <text x="552" y="352" fill="#c2410c" font-size="10.5" font-weight="700" font-family="'Consolas','Courier New',monospace">MODUL 3 · ATURAN DJP</text>
  <text x="552" y="372" fill="#0f172a" font-size="13.5" font-weight="700">Aturan .apk &amp; Whitelist</text>
  <text x="552" y="392" fill="#334155" font-size="11.6">Deteksi .apk (eskalasi TINGGI)</text>
  <text x="552" y="408" fill="#c2410c" font-size="11.6" font-weight="600">79 TLD &amp; domain sah pajak.go.id</text>

  <!-- Node 3: Joblib -->
  <rect x="28" y="484" width="744" height="40" rx="6" fill="#ffffff" stroke="#c2410c" stroke-width="1.5" />
  <text x="400" y="509" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700">Bundel Model Terlatih (model_phishing_pajak.joblib) · TF-IDF 3.000 + LinearSVC Platt + RF</text>"""


def _diagram_l_1_body() -> str:
    # Clean schematic UI wireframe for Web & Extension: viewBox 800 x 476, coords on 4px grid
    return """  <!-- Panel A: Web Cek Pesan Pajak -->
  <rect x="16" y="16" width="492" height="444" rx="8" fill="#f8fafc" stroke="#1e293b" stroke-width="1.5" />
  <text x="32" y="40" fill="#1d4ed8" font-size="11" font-weight="700" letter-spacing="0.8" font-family="'Consolas','Courier New',monospace">A. ANTARMUKA WEB (APP/FRONTEND/INDEX.HTML)</text>

  <!-- Header Web -->
  <rect x="28" y="52" width="468" height="44" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2" />
  <text x="44" y="79" fill="#0f3d75" font-size="14" font-weight="700">Cek Pesan Pajak</text>
  <rect x="240" y="62" width="76" height="24" rx="4" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.2" />
  <text x="278" y="78" text-anchor="middle" fill="#1d4ed8" font-size="11" font-weight="700">Cek Pesan</text>
  <rect x="324" y="62" width="92" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" stroke-width="1" />
  <text x="370" y="78" text-anchor="middle" fill="#475569" font-size="10.5">Web Resmi</text>
  <rect x="424" y="62" width="64" height="24" rx="4" fill="#fef2f2" stroke="#c2410c" stroke-width="1" />
  <text x="456" y="78" text-anchor="middle" fill="#c2410c" font-size="10.5" font-weight="700">.apk</text>

  <!-- Kolom Input Kiri -->
  <rect x="28" y="108" width="224" height="288" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2" />
  <text x="42" y="130" fill="#0f172a" font-size="13" font-weight="700">Periksa Chat WhatsApp</text>
  <rect x="42" y="142" width="112" height="24" rx="4" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1" />
  <text x="98" y="158" text-anchor="middle" fill="#1e293b" font-size="11" font-weight="600">Tempel &amp; Periksa</text>
  <rect x="42" y="176" width="196" height="96" rx="4" fill="#f8fafc" stroke="#94a3b8" stroke-width="1" />
  <text x="52" y="198" fill="#334155" font-size="11">Yth. Wajib Pajak, unduh</text>
  <text x="52" y="216" fill="#c2410c" font-size="11" font-weight="700">Pembaruan_Coretax_DJP.apk</text>
  <text x="52" y="234" fill="#334155" font-size="11">untuk verifikasi NPWP...</text>
  <text x="52" y="258" fill="#64748b" font-size="10">76 / 5.000 karakter</text>
  <rect x="42" y="284" width="196" height="32" rx="6" fill="#0f3d75" />
  <text x="140" y="305" text-anchor="middle" fill="#ffffff" font-size="12.5" font-weight="700">Periksa Pesan</text>
  <text x="42" y="336" fill="#475569" font-size="11" font-weight="600">Contoh Uji Cepat:</text>
  <rect x="42" y="346" width="62" height="34" rx="4" fill="#fef2f2" stroke="#c2410c" stroke-width="1" />
  <text x="73" y="367" text-anchor="middle" fill="#9a3412" font-size="10.5" font-weight="600">File .apk</text>
  <rect x="109" y="346" width="62" height="34" rx="4" fill="#fffbeb" stroke="#b45309" stroke-width="1" />
  <text x="140" y="367" text-anchor="middle" fill="#92400e" font-size="10.5" font-weight="600">Link Palsu</text>
  <rect x="176" y="346" width="62" height="34" rx="4" fill="#f0fdf4" stroke="#15803d" stroke-width="1" />
  <text x="207" y="367" text-anchor="middle" fill="#166534" font-size="10.5" font-weight="600">Resmi DJP</text>

  <!-- Kolom Hasil Kanan -->
  <rect x="264" y="108" width="232" height="288" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2" />
  <rect x="276" y="120" width="208" height="68" rx="6" fill="#fef2f2" stroke="#c2410c" stroke-width="1.5" />
  <text x="288" y="140" fill="#c2410c" font-size="10.5" font-weight="700">RISIKO TINGGI · SCAM 92%</text>
  <text x="288" y="160" fill="#7f1d1d" font-size="12" font-weight="700">Jangan Klik atau Download!</text>
  <text x="288" y="178" fill="#991b1b" font-size="10.5">Ada file .apk berbahaya.</text>

  <text x="276" y="210" fill="#0f172a" font-size="12" font-weight="700">Sorotan &amp; Kata Pemicu</text>
  <text x="276" y="228" fill="#475569" font-size="11">segera · unduh · instal</text>
  <text x="276" y="256" fill="#0f172a" font-size="12" font-weight="700">Alasan Deteksi (Awam)</text>
  <text x="276" y="274" fill="#334155" font-size="11">&bull; Lampiran .apk pencuri OTP</text>
  <text x="276" y="290" fill="#334155" font-size="11">&bull; Nada memaksa / ancam denda</text>
  <text x="276" y="316" fill="#0f172a" font-size="12" font-weight="700">Langkah Aman</text>
  <text x="276" y="334" fill="#334155" font-size="11">&bull; Jangan pasang .apk &amp; blokir</text>
  <text x="276" y="350" fill="#334155" font-size="11">&bull; Cek resmi di pajak.go.id</text>
  <rect x="276" y="362" width="100" height="22" rx="4" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1" />
  <text x="326" y="377" text-anchor="middle" fill="#1e293b" font-size="10.5">Salin Peringatan</text>
  <rect x="384" y="362" width="100" height="22" rx="4" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1" />
  <text x="434" y="377" text-anchor="middle" fill="#1e293b" font-size="10.5">Bagikan ke WA</text>

  <!-- Footer Web -->
  <rect x="28" y="408" width="468" height="40" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2" />
  <text x="44" y="432" fill="#475569" font-size="11.5">Prototipe TA UNSIA (TKT 6)</text>
  <rect x="348" y="416" width="136" height="24" rx="4" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.2" />
  <text x="416" y="432" text-anchor="middle" fill="#1d4ed8" font-size="11" font-weight="700">Info Akademik</text>

  <!-- Panel B: Ekstensi WhatsApp Web -->
  <rect x="524" y="16" width="260" height="444" rx="8" fill="#f8fafc" stroke="#1e293b" stroke-width="1.5" />
  <text x="538" y="40" fill="#1d4ed8" font-size="11" font-weight="700" letter-spacing="0.8" font-family="'Consolas','Courier New',monospace">B. EKSTENSI MANIFEST V3</text>

  <!-- Bubble Phishing -->
  <rect x="536" y="52" width="236" height="128" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2" />
  <text x="548" y="72" fill="#0f172a" font-size="12" font-weight="700">Pesan Masuk (+62 857-xxxx)</text>
  <text x="548" y="92" fill="#334155" font-size="11">Login djp-coretax-verifikasi.xyz</text>
  <text x="548" y="108" fill="#334155" font-size="11">sebelum pukul 17.00 WIB.</text>
  <rect x="548" y="122" width="212" height="44" rx="4" fill="#fef2f2" stroke="#c2410c" stroke-width="1.4" />
  <text x="558" y="140" fill="#9a3412" font-size="11" font-weight="700">TINGGI · Jangan Klik!</text>
  <text x="558" y="156" fill="#b91c1c" font-size="10.5">Tautan luar DJP (Scam 84%)</text>

  <!-- Bubble Resmi -->
  <rect x="536" y="192" width="236" height="124" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2" />
  <text x="548" y="212" fill="#0f172a" font-size="12" font-weight="700">Pesan Masuk (Info Resmi DJP)</text>
  <text x="548" y="232" fill="#334155" font-size="11">SPT via djponline.pajak.go.id</text>
  <text x="548" y="248" fill="#334155" font-size="11">atau hubungi Kring Pajak 1500200.</text>
  <rect x="548" y="262" width="212" height="42" rx="4" fill="#f0fdf4" stroke="#15803d" stroke-width="1.4" />
  <text x="558" y="280" fill="#166534" font-size="11" font-weight="700">RENDAH · Pola Resmi</text>
  <text x="558" y="295" fill="#15803d" font-size="10.5">Domain sah djponline.pajak.go.id</text>

  <!-- Popup Ekstensi -->
  <rect x="536" y="328" width="236" height="120" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2" />
  <text x="548" y="348" fill="#0f3d75" font-size="12" font-weight="700">Popup Ekstensi (popup.html)</text>
  <rect x="720" y="334" width="40" height="20" rx="4" fill="#f0fdf4" stroke="#15803d" stroke-width="1" />
  <text x="740" y="348" text-anchor="middle" fill="#166534" font-size="10.5" font-weight="700">Siap</text>
  <text x="548" y="372" fill="#334155" font-size="11">Tempel teks WA untuk diperiksa</text>
  <text x="548" y="388" fill="#475569" font-size="10.5">melalui POST /predict (top_k=5)</text>
  <rect x="548" y="404" width="212" height="30" rx="5" fill="#0f3d75" />
  <text x="654" y="423" text-anchor="middle" fill="#ffffff" font-size="12" font-weight="700">Cek Pesan Sekarang</text>"""


def _diagram_l_7_usecase_body() -> str:
    # UML Use Case Diagram: viewBox 800 x 440
    return """  <!-- System Boundary -->
  <rect x="184" y="24" width="432" height="388" rx="8" fill="#f8fafc" stroke="#1e293b" stroke-width="1.6" />
  <text x="400" y="50" text-anchor="middle" fill="#0f3d75" font-size="13" font-weight="700">Sistem Cek Pesan Pajak (TKT Level 6)</text>
  <text x="400" y="68" text-anchor="middle" fill="#475569" font-size="10.5" font-family="'Consolas','Courier New',monospace">Web · Ekstensi Chrome MV3 · FastAPI</text>

  <!-- Use Cases (Ovals) -->
  <ellipse cx="400" cy="116" rx="156" ry="28" fill="#ffffff" stroke="#1d4ed8" stroke-width="1.5" />
  <text x="400" y="120" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="600">Periksa Pesan WhatsApp (Tempel/Preset)</text>

  <ellipse cx="400" cy="184" rx="156" ry="28" fill="#ffffff" stroke="#1d4ed8" stroke-width="1.5" />
  <text x="400" y="188" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="600">Pindai Otomatis WhatsApp Web (MV3)</text>

  <ellipse cx="400" cy="252" rx="156" ry="28" fill="#ffffff" stroke="#475569" stroke-width="1.4" />
  <text x="400" y="256" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="600">Lihat Kanal Resmi DJP &amp; Ciri Scam</text>

  <ellipse cx="400" cy="320" rx="156" ry="28" fill="#fef2f2" stroke="#c2410c" stroke-width="1.5" />
  <text x="400" y="324" text-anchor="middle" fill="#7f1d1d" font-size="12" font-weight="600">Ikuti Panduan Darurat File .apk</text>

  <ellipse cx="400" cy="378" rx="156" ry="24" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.4" />
  <text x="400" y="382" text-anchor="middle" fill="#0f172a" font-size="11.5" font-weight="600">Tinjau Ringkasan Evaluasi &amp; XAI</text>

  <!-- Actor Left: Wajib Pajak -->
  <circle cx="84" cy="176" r="18" fill="#ffffff" stroke="#0f3d75" stroke-width="2" />
  <line x1="84" y1="194" x2="84" y2="246" stroke="#0f3d75" stroke-width="2" />
  <line x1="56" y1="214" x2="112" y2="214" stroke="#0f3d75" stroke-width="2" />
  <line x1="84" y1="246" x2="60" y2="282" stroke="#0f3d75" stroke-width="2" />
  <line x1="84" y1="246" x2="108" y2="282" stroke="#0f3d75" stroke-width="2" />
  <text x="84" y="304" text-anchor="middle" fill="#0f172a" font-size="12.5" font-weight="700">Wajib Pajak</text>
  <text x="84" y="320" text-anchor="middle" fill="#475569" font-size="10.5">(Pengguna Awam)</text>

  <!-- Actor Right: Penguji / Akademisi -->
  <circle cx="716" cy="240" r="18" fill="#ffffff" stroke="#c2410c" stroke-width="2" />
  <line x1="716" y1="258" x2="716" y2="310" stroke="#c2410c" stroke-width="2" />
  <line x1="688" y1="278" x2="744" y2="278" stroke="#c2410c" stroke-width="2" />
  <line x1="716" y1="310" x2="692" y2="346" stroke="#c2410c" stroke-width="2" />
  <line x1="716" y1="310" x2="740" y2="346" stroke="#c2410c" stroke-width="2" />
  <text x="716" y="368" text-anchor="middle" fill="#0f172a" font-size="12.5" font-weight="700">Penguji /</text>
  <text x="716" y="384" text-anchor="middle" fill="#0f172a" font-size="12.5" font-weight="700">Akademisi</text>

  <!-- Associations Left -->
  <line x1="114" y1="196" x2="246" y2="118" stroke="#475569" stroke-width="1.4" />
  <line x1="114" y1="210" x2="244" y2="184" stroke="#475569" stroke-width="1.4" />
  <line x1="114" y1="226" x2="244" y2="252" stroke="#475569" stroke-width="1.4" />
  <line x1="114" y1="240" x2="248" y2="318" stroke="#475569" stroke-width="1.4" />

  <!-- Associations Right -->
  <line x1="686" y1="262" x2="554" y2="120" stroke="#475569" stroke-width="1.4" />
  <line x1="686" y1="286" x2="554" y2="378" stroke="#475569" stroke-width="1.4" />"""


def _diagram_l_8_sequence_body() -> str:
    # UML Sequence Diagram: viewBox 820 x 512 (widened lifelines + 11px labels for A4 legibility)
    return """  <!-- Lifelines headers -->
  <rect x="16" y="20" width="128" height="48" rx="6" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.5" />
  <text x="80" y="42" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">Pengguna</text>
  <text x="80" y="58" text-anchor="middle" fill="#475569" font-size="10.5">(Wajib Pajak)</text>

  <rect x="180" y="20" width="136" height="48" rx="6" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.5" />
  <text x="248" y="42" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">Web / Ekstensi</text>
  <text x="248" y="58" text-anchor="middle" fill="#475569" font-size="10.5">(UI / MV3)</text>

  <rect x="352" y="20" width="132" height="48" rx="6" fill="#f1f5f9" stroke="#1e293b" stroke-width="1.5" />
  <text x="418" y="42" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">REST API</text>
  <text x="418" y="58" text-anchor="middle" fill="#475569" font-size="10.5">(api.py)</text>

  <rect x="516" y="20" width="136" height="48" rx="6" fill="#f1f5f9" stroke="#1e293b" stroke-width="1.5" />
  <text x="584" y="42" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">Mesin Inferensi</text>
  <text x="584" y="58" text-anchor="middle" fill="#475569" font-size="10.5">(inference.py)</text>

  <rect x="676" y="20" width="128" height="48" rx="6" fill="rgba(194,65,12,0.08)" stroke="#c2410c" stroke-width="1.5" />
  <text x="740" y="42" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">Model &amp; Aturan</text>
  <text x="740" y="58" text-anchor="middle" fill="#c2410c" font-size="10.5">(.joblib + DJP)</text>

  <!-- Vertical dashed lifelines -->
  <line x1="80" y1="68" x2="80" y2="448" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4" />
  <line x1="248" y1="68" x2="248" y2="448" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4" />
  <line x1="418" y1="68" x2="418" y2="448" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4" />
  <line x1="584" y1="68" x2="584" y2="448" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4" />
  <line x1="740" y1="68" x2="740" y2="448" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4" />

  <!-- Activation bars -->
  <rect x="242" y="108" width="12" height="328" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1" />
  <rect x="412" y="148" width="12" height="248" fill="#e2e8f0" stroke="#475569" stroke-width="1" />
  <rect x="578" y="188" width="12" height="168" fill="#e2e8f0" stroke="#475569" stroke-width="1" />
  <rect x="734" y="220" width="12" height="92" fill="#ffedd5" stroke="#c2410c" stroke-width="1" />

  <!-- Messages (11px labels with clean white halos) -->
  <line x1="80" y1="112" x2="240" y2="112" stroke="#1e293b" stroke-width="1.6" marker-end="url(#arrow)" />
  <rect x="88" y="88" width="146" height="18" rx="2" fill="#ffffff" />
  <text x="161" y="101" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="600">1. Tempel / klik periksa</text>

  <line x1="254" y1="152" x2="410" y2="152" stroke="#1d4ed8" stroke-width="1.6" marker-end="url(#arrow-link)" />
  <rect x="260" y="128" width="146" height="18" rx="2" fill="#ffffff" />
  <text x="333" y="141" text-anchor="middle" fill="#1d4ed8" font-size="11" font-weight="600">2. POST /predict (top_k)</text>

  <line x1="424" y1="192" x2="576" y2="192" stroke="#475569" stroke-width="1.6" marker-end="url(#arrow)" />
  <rect x="430" y="168" width="142" height="18" rx="2" fill="#ffffff" />
  <text x="501" y="181" text-anchor="middle" fill="#334155" font-size="11" font-weight="600">3. predict_message()</text>

  <line x1="590" y1="228" x2="732" y2="228" stroke="#c2410c" stroke-width="1.6" marker-end="url(#arrow-accent)" />
  <rect x="596" y="204" width="132" height="18" rx="2" fill="#ffffff" />
  <text x="662" y="217" text-anchor="middle" fill="#9a3412" font-size="11" font-weight="600">4. TF-IDF + Platt</text>

  <line x1="732" y1="268" x2="590" y2="268" stroke="#c2410c" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#arrow-accent)" />
  <rect x="596" y="244" width="132" height="18" rx="2" fill="#ffffff" />
  <text x="662" y="257" text-anchor="middle" fill="#9a3412" font-size="11">5. Skor &amp; bobot kata</text>

  <line x1="590" y1="304" x2="732" y2="304" stroke="#475569" stroke-width="1.5" marker-end="url(#arrow)" />
  <rect x="596" y="280" width="132" height="18" rx="2" fill="#ffffff" />
  <text x="662" y="293" text-anchor="middle" fill="#334155" font-size="11">6. Cek .apk &amp; DJP</text>

  <line x1="576" y1="348" x2="424" y2="348" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#arrow)" />
  <rect x="428" y="324" width="146" height="18" rx="2" fill="#ffffff" />
  <text x="501" y="337" text-anchor="middle" fill="#334155" font-size="11">7. Risiko &amp; alasan awam</text>

  <line x1="410" y1="388" x2="254" y2="388" stroke="#1d4ed8" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#arrow-link)" />
  <rect x="260" y="364" width="146" height="18" rx="2" fill="#ffffff" />
  <text x="333" y="377" text-anchor="middle" fill="#1d4ed8" font-size="11">8. HTTP 200 JSON</text>

  <line x1="240" y1="428" x2="80" y2="428" stroke="#1e293b" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#arrow)" />
  <rect x="88" y="404" width="146" height="18" rx="2" fill="#ffffff" />
  <text x="161" y="417" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="600">9. Badge &amp; saran</text>

  <!-- Bottom note (2 lines for A4 readability) -->
  <rect x="16" y="456" width="788" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2" />
  <text x="410" y="474" text-anchor="middle" fill="#334155" font-size="11.2" font-weight="600">Catatan Aturan Hibrida: lampiran .apk selalu memicu risiko TINGGI (prioritas tertinggi).</text>
  <text x="410" y="491" text-anchor="middle" fill="#475569" font-size="11.2">Domain resmi pajak.go.id tanpa .apk maupun domain asing menahan skor &ge;0,50 pada status WASPADA.</text>"""


def _find_browser() -> Path:
    for cand in CHROME_CANDIDATES:
        if cand.exists():
            return cand
    raise FileNotFoundError("Microsoft Edge atau Google Chrome tidak ditemukan.")


def _render_html_to_png(
    html_text: str, out_png: Path, width: int, height: int, scale: int = 3
) -> Path:
    browser = _find_browser()
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".html", encoding="utf-8", delete=False
    ) as tmp:
        tmp.write(html_text)
        tmp_html = Path(tmp.name)

    url = tmp_html.resolve().as_uri()
    cmd = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--force-device-scale-factor={scale}",
        f"--window-size={width},{height}",
        f"--screenshot={out_png.resolve()}",
        url,
    ]
    res = subprocess.run(cmd, check=False, capture_output=True, text=True, timeout=30)
    if res.returncode != 0 or not out_png.exists():
        tmp_html.unlink(missing_ok=True)
        raise RuntimeError(f"Gagal render {out_png.name}: {res.stderr or res.stdout}")
    return tmp_html


def build_all_diagrams(verify_dir: Path | None = None) -> list[Path]:
    specs = (
        (
            "Gambar 1.1 Tahapan Metode Penelitian",
            "Diagram alir enam tahapan metode penelitian dari kurasi korpus hingga prototipe TKT 6.",
            800,
            344,
            _diagram_1_1_body(),
            ASSET_DIR / "Gambar 1.1 Tahapan Metode Penelitian.png",
        ),
        (
            "Gambar 2.1 Bagan Alir Prosedur Eksperimen",
            "Diagram alir tiga zona eksperimen LinearSVC Platt vs Random Forest beserta jalur kontrol bias.",
            824,
            620,
            _diagram_2_1_body(),
            ASSET_DIR / "Gambar 2.1 Bagan Alir Prosedur Eksperimen.png",
        ),
        (
            "Gambar 3.1 Arsitektur Sistem Terpadu",
            "Arsitektur tiga zona meliputi web, ekstensi Manifest V3, FastAPI, inferensi, dan bundel model.",
            800,
            548,
            _diagram_3_1_body(),
            ASSET_DIR / "Gambar 3.1 Arsitektur Sistem Terpadu.png",
        ),
        (
            "Gambar L.1 Rancangan Antarmuka Purwarupa dan Ekstensi",
            "Wireframe antarmuka web Cek Pesan Pajak dan ekstensi WhatsApp Web Manifest V3.",
            800,
            476,
            _diagram_l_1_body(),
            ASSET_DIR / "Gambar L.1 Rancangan Antarmuka Purwarupa dan Ekstensi.png",
        ),
        (
            "Gambar L.2 Diagram Use Case Sistem Cek Pesan Pajak",
            "Diagram Use Case UML interaksi wajib pajak dan penguji dengan sistem Cek Pesan Pajak TKT 6.",
            800,
            440,
            _diagram_l_7_usecase_body(),
            ASSET_DIR / "Gambar L.2 Diagram Use Case Sistem Cek Pesan Pajak.png",
        ),
        (
            "Gambar L.3 Diagram Sequence Alur Inferensi Pesan Pajak",
            "Diagram Sequence UML alur pemeriksaan pesan dari antarmuka/ekstensi ke FastAPI dan aturan DJP.",
            820,
            512,
            _diagram_l_8_sequence_body(),
            ASSET_DIR / "Gambar L.3 Diagram Sequence Alur Inferensi Pesan Pajak.png",
        ),
    )

    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    if verify_dir is not None:
        verify_dir.mkdir(parents=True, exist_ok=True)

    html_files: list[Path] = []
    for title, desc, w, h, body, out_png in specs:
        html_doc = SVG_SHELL.format(title=title, desc=desc, vb_w=w, vb_h=h, body=body)
        tmp_html = _render_html_to_png(html_doc, out_png, width=w, height=h, scale=3)
        if verify_dir is not None:
            saved_html = verify_dir / f"{out_png.stem}.html"
            saved_html.write_text(html_doc, encoding="utf-8")
            html_files.append(saved_html)
        tmp_html.unlink(missing_ok=True)
        print(f"[OK] {out_png.name} ({w*3}x{h*3})")
    return html_files


def main() -> None:
    parser = argparse.ArgumentParser(description="Bangun ulang 4 bagan TA UNSIA resolusi tinggi.")
    parser.add_argument(
        "--save-html-dir",
        type=Path,
        default=None,
        help="Simpan berkas HTML sumber sementara untuk audit self_check & verify_geometry.",
    )
    parser.add_argument(
        "--checker-dir",
        type=Path,
        default=None,
        help="Direktori skrip audit opsional (self_check.py & verify_geometry.py). Dapat juga diisi lewat DIAGRAM_CHECKER_DIR.",
    )
    args = parser.parse_args()
    html_files = build_all_diagrams(verify_dir=args.save_html_dir)
    if args.save_html_dir is not None:
        env_checker = os.environ.get("DIAGRAM_CHECKER_DIR")
        skill_scripts = args.checker_dir or (Path(env_checker) if env_checker else None)
        if skill_scripts is None or not skill_scripts.is_dir():
            print("[SKIP] Audit HTML dilewati (--checker-dir / DIAGRAM_CHECKER_DIR tidak diset).")
            return
        for hf in html_files:
            for checker in ("self_check.py", "verify_geometry.py"):
                cmd = [sys.executable, str(skill_scripts / checker)]
                if checker == "self_check.py":
                    cmd.append("--offline")
                cmd.append(str(hf))
                res = subprocess.run(cmd, capture_output=True, text=True, check=False)
                print(f"[{checker} :: {hf.name}] rc={res.returncode}")
                if res.stdout.strip():
                    print(" ", res.stdout.strip().replace("\n", " | "))
                if res.returncode != 0 and res.stderr.strip():
                    print("  ERR:", res.stderr.strip())


if __name__ == "__main__":
    main()
