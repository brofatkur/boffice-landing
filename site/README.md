# BOffice company site (redesign)

Static multi-page redesign of [boffice.co.id](https://boffice.co.id) for **PT. Boffice Global Ventura**.

This folder is independent of the existing landing files at the repo root (`index.html`, `sosmed.html`, `keuangan.html`). Those files are unchanged.

## Pages

| File | Page |
| --- | --- |
| `index.html` | Beranda — All in One Business Solutions |
| `kantor.html` | Layanan Kantor (Virtual Office, Private Office, Coworking, Dedicated Desk, Ruang Meeting, Ruang Acara) |
| `legal.html` | Legal (alamat PT/CV, SKDU dan MoU, paket pendirian PT) |
| `keuangan.html` | Keuangan dan Pajak |
| `sosmed.html` | Sosial Media |
| `tentang.html` | Tentang Kami |
| `promo.html` | Promo |
| `kontak.html` | Kontak (Kuta HQ, Denpasar, Sanur) |
| `blog.html` | Blog index linking to existing WordPress posts |

Languages: Indonesian (default), English, 中文. Choice is saved in `localStorage` (`boffice_lang`).

## Local preview

```bash
cd site
python3 -m http.server 8765
```

Open http://localhost:8765/

## Rebuild HTML

Copy is in `src/build.py`. After editing:

```bash
python3 site/src/build.py
```

## Deploy (static files)

Upload the contents of `site/` to any static host (shared hosting `public_html`, GitHub Pages, Cloudflare Pages, Netlify, or an S3/R2 bucket).

- Document root should be the `site/` folder, not the repo root, if this redesign replaces WordPress.
- Keep WordPress blog URLs live, or add redirects, because `blog.html` links to the current `https://boffice.co.id/...` posts.
- No PHP, database, or build step is required on the server.
- Point the domain at the host, enable HTTPS, and keep `index.html` as the default document.

Example with GitHub Pages: publish the `site/` directory (or copy it to a `gh-pages` branch).

## Prices that still need owner confirmation

Every listed price on the site has a `data-confirm` attribute. Please confirm these figures before go-live. Amounts below follow the existing landing strings and the current boffice.co.id homepage unless noted.

| `data-confirm` | Item | Amount shown |
| --- | --- | --- |
| `vo-year` | Virtual Office | Rp 4.000.000 / tahun |
| `cw-day` | Coworking harian | Rp 50.000 / hari |
| `cw-month` | Coworking bulanan | Rp 700.000 / bulan |
| `dd-month` | Dedicated desk | Rp 1.000.000 / bulan |
| `po-small-month` | Private office small | Rp 2.500.000 / bulan |
| `po-medium-month` | Private office medium | Rp 3.500.000 / bulan |
| `po-medium-day` | Private office medium harian | Rp 200.000 / hari |
| `meeting-hour` | Ruang meeting | Rp 150.000 / jam |
| `event-person` | Ruang acara | mulai Rp 100.000 / orang |
| `pt-perorangan-list` | PT Perorangan harga coret | Rp 3.000.000 |
| `pt-perorangan-promo` | PT Perorangan promo -30% | Rp 2.100.000 |
| `cv-from` | Pendirian CV | mulai Rp 7.000.000 |
| `pt-pmdn-from` | Pendirian PT | mulai Rp 8.500.000 |
| `nib-from` | NIB Only | mulai Rp 3.000.000 |
| `lk-report` | Penyusunan laporan keuangan | Rp 2.500.000 |
| `lk-tax-novat` | Laporan keuangan pajak tanpa PPN | Rp 3.000.000 |
| `lk-tax-vat` | Laporan keuangan pajak + faktur PPN | Rp 4.500.000 |
| `npwp-badan` | NPWP Badan | Rp 500.000 |
| `npwp-pribadi` | NPWP Pribadi | Rp 500.000 |
| `npwp-ubah` | Perubahan data wajib pajak | Rp 500.000 |
| `sosmed-month` | Social Media Management | mulai Rp 2.000.000 / bulan |
| `bonus-logo` | Bonus logo dan brand desain | senilai Rp 3.000.000 |
| `bonus-web` | Bonus website company profile | senilai Rp 5.000.000 |

### Conflicting figures found on the live WordPress site (not used as the displayed price)

These appeared on inner pages and should be confirmed or discarded:

- `/private-office/` lists Private Office Small at **Rp 2.000.000 / bulan** (homepage and landing: Rp 2.500.000).
- `/ruang-meeting/` lists **Rp 60.000 / orang / jam** (homepage and landing: Rp 150.000 / jam).
- `/virtual-office-denpasar/` and `/virtual-office-kuta-bali/` list promo packages at Rp 2.000.000, Rp 2.500.000, and Rp 9.000.000 per year. Those pages also contain claims such as 4.9/5 and 500+ klien, which are **not** used on this redesign.
- Contact hours differ between `/hubungi-kami/` and the Denpasar landing. Hours on `kontak.html` ask visitors to confirm before visiting.

SKDU and MoU are described without a published fee; cost is confirmed during consultation.

## Content notes

- Company name in the footer: PT. Boffice Global Ventura.
- Template leftovers from the old site (Nexpace, Surabaya, dummy phone/email, wrong PT name, fake testimonials, member counters) are omitted.
- Logo files are copied unchanged from `/assets`.
