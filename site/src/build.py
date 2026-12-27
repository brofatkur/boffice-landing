#!/usr/bin/env python3
"""Generate the BOffice static multi-page site into site/."""
from __future__ import annotations

import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "posts.json"

WA_ICON = (
    '<svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor">'
    '<path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/>'
    "</svg>"
)

# Lucide-style 24px stroke icons
ICONS = {
    "building": '<path d="M6 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18"/><path d="M6 12H4a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h2"/><path d="M18 9h2a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-2"/><path d="M10 6h4"/><path d="M10 10h4"/><path d="M10 14h4"/><path d="M10 18h4"/>',
    "briefcase": '<rect width="20" height="14" x="2" y="7" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    "scale": '<path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>',
    "calc": '<rect width="16" height="20" x="4" y="2" rx="2"/><line x1="8" x2="16" y1="6" y2="6"/><line x1="16" x2="16" y1="14" y2="18"/><path d="M16 10h.01"/><path d="M12 10h.01"/><path d="M8 10h.01"/><path d="M12 14h.01"/><path d="M8 14h.01"/><path d="M12 18h.01"/><path d="M8 18h.01"/>',
    "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" x2="15.42" y1="13.51" y2="17.49"/><line x1="15.41" x2="8.59" y1="6.51" y2="10.49"/>',
    "wifi": '<path d="M12 20h.01"/><path d="M2 8.82a15 15 0 0 1 20 0"/><path d="M5 12.859a10 10 0 0 1 14 0"/><path d="M8.5 16.429a5 5 0 0 1 7 0"/>',
    "coffee": '<path d="M10 2v2"/><path d="M14 2v2"/><path d="M16 8a1 1 0 0 1 1 1v8a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4V9a1 1 0 0 1 1-1h14a4 4 0 1 1 0 8h-1"/><path d="M6 2v2"/>',
    "printer": '<path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><path d="M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6"/><rect x="6" y="14" width="12" height="8" rx="1"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "monitor": '<rect width="20" height="14" x="2" y="3" rx="2"/><line x1="8" x2="16" y1="21" y2="21"/><line x1="12" x2="12" y1="17" y2="21"/>',
    "calendar": '<path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/>',
    "msg": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
    "map": '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
    "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
    "spark": '<path d="M9.937 15.5A2 2 0 0 0 8.5 14.063l-6.135-1.582a.5.5 0 0 1 0-.962L8.5 9.936A2 2 0 0 0 9.937 8.5l1.582-6.135a.5.5 0 0 1 .963 0L14.063 8.5A2 2 0 0 0 15.5 9.937l6.135 1.581a.5.5 0 0 1 0 .964L15.5 14.063a2 2 0 0 0-1.437 1.437l-1.582 6.135a.5.5 0 0 1-.963 0z"/>',
    "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    "menu": '<line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="18" y2="18"/>',
    "book": '<path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/>',
    "gift": '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"/>',
}


def icon(name: str) -> str:
    return (
        f'<span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" '
        f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        f'{ICONS[name]}</svg></span>'
    )


def rp(n: int) -> str:
    return "Rp " + f"{n:,}".replace(",", ".")


def price(n: int, confirm: str) -> str:
    return f'<span data-p="{n}" data-confirm="{confirm}">{rp(n)}</span>'


def cta(wa_key: str = "wa_general", extra: str = "") -> str:
    cls = "btn btn-cta" + ((" " + extra) if extra else "")
    return (
        f'<a class="{cls}" data-wa="{wa_key}" href="https://wa.me/62811392146" '
        f'rel="noopener" target="_blank">{WA_ICON}<span>+62 811-392-146</span></a>'
    )


# key: (id, en, zh)
S = {
    "skip": ("Langsung ke konten", "Skip to content", "跳到内容"),
    "lang_label": ("Pilih bahasa", "Choose language", "选择语言"),
    "menu": ("Menu", "Menu", "菜单"),
    "logo_alt": ("Logo BOffice", "BOffice logo", "BOffice 标志"),
    "nav_home": ("Beranda", "Home", "首页"),
    "nav_svc": ("Layanan", "Services", "服务"),
    "nav_kantor": ("Layanan Kantor", "Office Services", "办公服务"),
    "nav_legal": ("Legal", "Legal", "法务"),
    "nav_keu": ("Keuangan & Pajak", "Finance & Tax", "财务与税务"),
    "nav_sos": ("Sosial Media", "Social Media", "社交媒体"),
    "nav_about": ("Tentang Kami", "About", "关于我们"),
    "nav_promo": ("Promo", "Promo", "优惠"),
    "nav_blog": ("Blog", "Blog", "博客"),
    "nav_contact": ("Kontak", "Contact", "联系"),
    "fab_aria": ("Hubungi BOffice +62 811-392-146", "Contact BOffice +62 811-392-146", "联系 BOffice +62 811-392-146"),
    "tagline": ("All in One Business Solutions", "All in One Business Solutions", "一站式商务解决方案"),
    "ft_about": (
        "BOffice dikelola oleh PT. Boffice Global Ventura. Kantor, legalitas, keuangan & pajak, hingga media sosial dalam satu mitra di Bali.",
        "BOffice is run by PT. Boffice Global Ventura. Office, legal setup, finance & tax, and social media from one partner in Bali.",
        "BOffice 由 PT. Boffice Global Ventura 运营。办公、法务、财务税务与社交媒体，巴厘岛一站式伙伴。",
    ),
    "ft_loc": ("3 Lokasi", "3 Locations", "3 个地点"),
    "loc_kuta": (
        "Kuta HQ · Jl. Dewi Sartika No. 2, Tuban, Kuta, Badung, Bali 80361",
        "Kuta HQ · Jl. Dewi Sartika No. 2, Tuban, Kuta, Badung, Bali 80361",
        "库塔总部 · Jl. Dewi Sartika No. 2, Tuban, Kuta, Badung, Bali 80361",
    ),
    "loc_dps": ("Denpasar · Jl. Diponegoro No. 222", "Denpasar · Jl. Diponegoro No. 222", "登巴萨 · Jl. Diponegoro No. 222"),
    "loc_sanur": ("Sanur · Jl. Matahari Terbit No. 18", "Sanur · Jl. Matahari Terbit No. 18", "沙努尔 · Jl. Matahari Terbit No. 18"),
    "ft_contact": ("Kontak", "Contact", "联系方式"),
    "ft_pages": ("Halaman", "Pages", "页面"),
    "ft_copy": (
        "© 2026 PT. Boffice Global Ventura · Bali, Indonesia. Harga dapat berubah; konfirmasikan via WhatsApp. Informasi di situs ini bukan nasihat hukum atau pajak.",
        "© 2026 PT. Boffice Global Ventura · Bali, Indonesia. Prices may change; please confirm on WhatsApp. Information on this site is not legal or tax advice.",
        "© 2026 PT. Boffice Global Ventura · 印度尼西亚巴厘岛。价格可能调整，请通过 WhatsApp 确认。本网站信息不构成法律或税务建议。",
    ),
    "wa_general": (
        "Halo BOffice, saya ingin konsultasi gratis tentang layanan BOffice.",
        "Hi BOffice, I'd like a free consultation about your services.",
        "您好 BOffice，我想免费咨询贵公司的服务。",
    ),
    "wa_vo": (
        "Halo BOffice, saya tertarik Virtual Office. Mohon info lokasi dan ketersediaannya.",
        "Hi BOffice, I'm interested in the Virtual Office. Please share location and availability.",
        "您好 BOffice，我对虚拟办公室感兴趣，请告知地点和名额。",
    ),
    "wa_space": (
        "Halo BOffice, saya ingin tanya ruang kerja (coworking / desk / private office / meeting / acara).",
        "Hi BOffice, I'd like to ask about workspace (coworking / desk / private office / meeting / event).",
        "您好 BOffice，我想咨询办公空间。",
    ),
    "wa_legal": (
        "Halo BOffice, saya ingin konsultasi legalitas (alamat PT/CV, SKDU, MoU, pendirian usaha).",
        "Hi BOffice, I'd like to ask about legal setup (PT/CV address, SKDU, MoU, company formation).",
        "您好 BOffice，我想咨询法务（PT/CV 地址、SKDU、MoU、公司注册）。",
    ),
    "wa_fin": (
        "Halo BOffice, saya ingin konsultasi laporan keuangan dan pajak usaha saya.",
        "Hi BOffice, I'd like to ask about financial reports and tax for my business.",
        "您好 BOffice，我想咨询财务报表和税务。",
    ),
    "wa_sos": (
        "Halo BOffice, saya tertarik paket Social Media Management plus bonus auto-reply komentar dan DM Instagram.",
        "Hi BOffice, I'm interested in Social Media Management plus the Instagram comment and DM auto-reply bonus.",
        "您好 BOffice，我对社交媒体代运营及 Instagram 评论与私信自动回复赠品感兴趣。",
    ),
    "home_title": (
        "BOffice – All in One Business Solutions di Bali | Kantor, Legal, Pajak & Sosmed",
        "BOffice – All in One Business Solutions in Bali | Office, Legal, Tax & Social",
        "BOffice – 巴厘岛一站式商务解决方案 | 办公、法务、税务与社媒",
    ),
    "home_desc": (
        "Satu mitra untuk Virtual Office, ruang kerja, legalitas PT/CV, keuangan & pajak, dan kelola media sosial di Bali. Konsultasi via WhatsApp +62 811-392-146.",
        "One partner for Virtual Office, workspace, PT/CV setup, finance & tax, and social media in Bali. WhatsApp +62 811-392-146.",
        "虚拟办公室、办公空间、PT/CV 注册、财务税务与社交媒体代运营，巴厘岛一个伙伴全搞定。WhatsApp +62 811-392-146。",
    ),
    "h_eye": ("All in One Business Solutions", "All in One Business Solutions", "一站式商务解决方案"),
    "h_title": (
        "Kantor, legal, pajak & sosmed <em>di satu tempat</em>",
        "Office, legal, tax & social media, <em>all in one place</em>",
        "办公、法务、税务、社媒，<em>一处全搞定</em>",
    ),
    "h_lead": (
        "BOffice di Bali membantu Anda mengurus alamat bisnis, ruang kerja, pendirian usaha, pembukuan, dan konten Instagram tanpa harus merakit banyak vendor.",
        "BOffice in Bali helps you handle a business address, workspace, company setup, bookkeeping, and Instagram content without juggling many vendors.",
        "BOffice 在巴厘岛协助您处理商业地址、办公空间、公司注册、记账和 Instagram 内容，无需对接多家供应商。",
    ),
    "h_more": ("Lihat layanan", "See services", "查看服务"),
    "chip1": ("3 lokasi di Bali", "3 locations in Bali", "巴厘岛 3 个地点"),
    "chip2": ("Free trial coworking 1 hari", "1-day free coworking trial", "共享办公免费试用 1 天"),
    "chip3": ("Harga tertera jelas", "Clear listed prices", "价格清楚列明"),
    "h_img_alt": ("Ilustrasi ruang kerja BOffice", "Illustration of a BOffice workspace", "BOffice 办公空间示意图"),
    "svc_k": ("Layanan", "Services", "服务"),
    "svc_h": ("Empat pilar All in One Business Solutions", "Four pillars of All in One Business Solutions", "一站式方案的四大支柱"),
    "svc_sub": (
        "Pilih satu layanan atau gabungkan sesuai kebutuhan. Konsultasi awal gratis.",
        "Pick one service or combine several. The first consultation is free.",
        "可单选或按需组合。首次咨询免费。",
    ),
    "p_kantor_h": ("Kantor", "Office", "办公"),
    "p_kantor_p": (
        "Virtual Office, Private Office, Coworking, Dedicated Desk, Ruang Meeting, dan Ruang Acara.",
        "Virtual Office, Private Office, Coworking, Dedicated Desk, Meeting Room, and Event Room.",
        "虚拟办公室、独立办公室、共享办公、固定工位、会议室与活动场地。",
    ),
    "p_legal_h": ("Legal", "Legal", "法务"),
    "p_legal_p": (
        "Alamat PT/CV, SKDU dan MoU, serta paket pendirian PT.",
        "PT/CV address, SKDU and MoU, plus PT setup packages.",
        "PT/CV 地址、SKDU 与 MoU，以及 PT 注册套餐。",
    ),
    "p_keu_h": ("Keuangan & Pajak", "Finance & Tax", "财务与税务"),
    "p_keu_p": (
        "Konsultasi, pembukuan, dan laporan keuangan untuk usaha Anda.",
        "Consultation, bookkeeping, and financial reports for your business.",
        "咨询、记账与财务报表。",
    ),
    "p_sos_h": ("Sosial Media", "Social Media", "社交媒体"),
    "p_sos_p": (
        "Management konten plus bonus auto-reply komentar dan DM Instagram.",
        "Content management plus Instagram comment and DM auto-reply as a bonus.",
        "内容代运营，并赠送 Instagram 评论与私信自动回复。",
    ),
    "see": ("Lihat detail →", "See details →", "查看详情 →"),
    "how_k": ("Cara kerja", "How it works", "合作流程"),
    "how_h": ("Empat langkah, tanpa ribet", "Four simple steps", "四步搞定"),
    "st1h": ("Hubungi kami", "Get in touch", "联系我们"),
    "st1p": ("Ceritakan kebutuhan Anda. Konsultasi gratis.", "Tell us what you need. Consultation is free.", "告诉我们您的需求，咨询免费。"),
    "st2h": ("Kirim dokumen", "Send documents", "发送资料"),
    "st2p": ("Kami beri daftar dokumen yang perlu disiapkan.", "We send a simple checklist of what to prepare.", "我们会给您一份资料清单。"),
    "st3h": ("Kami proses", "We handle it", "我们办理"),
    "st3p": ("Tim kami mengerjakan, Anda fokus ke bisnis.", "Our team does the work, you focus on the business.", "团队负责执行，您专注经营。"),
    "st4h": ("Selesai", "Done", "完成"),
    "st4p": ("Hasil diserahkan. Biaya jelas sejak awal.", "You get the result. Costs are clear from the start.", "交付成果，费用事先清楚。"),
    "fin_h": ("Konsultasi gratis, mulai hari ini", "Free consultation, starting today", "今天就开始免费咨询"),
    "fin_p": (
        "Sampaikan kebutuhan kantor, legal, pajak, atau sosmed. Kami bantu petakan langkah berikutnya.",
        "Tell us whether you need office, legal, tax, or social media help. We will map the next step.",
        "告诉我们您需要办公、法务、税务还是社媒支持，我们协助规划下一步。",
    ),
    "price_note": (
        "*Harga mengikuti daftar landing BOffice dan beranda boffice.co.id. Pemilik masih perlu mengonfirmasi. Ruang meeting dan private office perlu reservasi.",
        "*Prices follow the BOffice landing list and the boffice.co.id homepage. The owner still needs to confirm them. Meeting rooms and private offices need a booking.",
        "*价格依据 BOffice 落地页与官网首页，仍待业主确认。会议室与独立办公室需预约。",
    ),
    # kantor
    "kan_title": ("Layanan Kantor di Bali | Virtual Office, Coworking, Meeting | BOffice", "Office Services in Bali | Virtual Office, Coworking, Meeting | BOffice", "巴厘岛办公服务 | 虚拟办公室、共享办公、会议室 | BOffice"),
    "kan_desc": ("Virtual Office 3 lokasi, private office, coworking, dedicated desk, ruang meeting, dan ruang acara di BOffice Bali.", "Virtual Office at 3 locations, private office, coworking, dedicated desk, meeting room, and event room at BOffice Bali.", "巴厘岛 3 个地点虚拟办公室、独立办公室、共享办公、固定工位、会议室与活动场地。"),
    "kan_h": ("Ruang kerja dan alamat bisnis di Bali", "Workspace and a business address in Bali", "巴厘岛办公空间与商业地址"),
    "kan_lead": ("Dari alamat virtual hingga ruang acara. Fasilitas meliputi Wi-Fi cepat, printing dan scanning, coffee and tea bar, lounge, serta akses 24/7 untuk member bulanan.", "From a virtual address to an event room. Facilities include fast Wi-Fi, printing and scanning, a coffee and tea bar, a lounge, and 24/7 access for monthly members.", "从虚拟地址到活动场地。设施包括高速 Wi-Fi、打印扫描、咖啡茶水吧、休息区，月度会员可 24/7 使用。"),
    "vo_h": ("Virtual Office", "Virtual Office", "虚拟办公室"),
    "vo_p": ("Alamat bisnis premium di Bali tanpa sewa kantor fisik. Pilih 1 dari 3 lokasi.", "A premium Bali business address without renting a physical office. Choose 1 of 3 locations.", "无需租实体办公室，即可拥有巴厘岛优质商业地址。3 选 1。"),
    "per_year": ("per tahun · pilih 1 dari 3 lokasi", "per year · choose 1 of 3 locations", "每年 · 3 个地点任选其一"),
    "vo_f1": ("Alamat bisnis premium (pilih 1 dari 3 lokasi)", "Premium business address (choose 1 of 3 locations)", "优质商业地址（3 选 1）"),
    "vo_f2": ("Surat keterangan gedung gratis", "Free building domicile letter", "免费楼宇证明信"),
    "vo_f3": ("Mail and package handling", "Mail and package handling", "信件与包裹代收"),
    "vo_f4": ("Tim legal responsif", "Responsive legal team", "响应迅速的法务团队"),
    "vo_f5": ("Kredit ruang meeting", "Meeting room credit", "会议室使用额度"),
    "vo_f6": ("Tim proaktif di lokasi", "Proactive on-site team", "现场团队积极服务"),
    "po_h": ("Private Office", "Private Office", "独立办公室"),
    "po_p": ("Ruang sendiri untuk fokus atau tim kecil. Internet, minuman, dan area komunal termasuk dalam satu harga.", "Your own room for focused work or a small team. Internet, drinks, and communal areas are included.", "独立空间，适合专注工作或小团队。含网络、饮品与公共区域。"),
    "po_s": ("Private office small / bulan", "Private office small / month", "独立办公室（小）/月"),
    "po_m": ("Private office medium / bulan", "Private office medium / month", "独立办公室（中）/月"),
    "po_d": ("Private office medium / hari", "Private office medium / day", "独立办公室（中）/天"),
    "po_sz": ("Halaman Private Office di situs lama mencantumkan small 5 m² (2 meja) dan medium 6,5 m² (3 meja). Ukuran perlu dikonfirmasi.", "The old Private Office page lists small as 5 m² (2 desks) and medium as 6.5 m² (3 desks). Sizes need confirmation.", "旧站独立办公室页面标注小间 5 m²（2 桌）、中厅 6.5 m²（3 桌）。尺寸待确认。"),
    "cw_h": ("Coworking", "Coworking", "共享办公"),
    "cw_p": ("Ruang kerja bersama semi-privat untuk freelancer, startup, dan pekerja jarak jauh. Bisa langsung datang; tersedia free trial 1 hari.", "A semi-private shared workspace for freelancers, startups, and remote workers. Walk-ins welcome; 1-day free trial available.", "半开放共享空间，适合自由职业者、初创与远程工作者。可直接到访，提供 1 天免费试用。"),
    "cw_d": ("Coworking harian", "Coworking, daily", "共享办公（按天）"),
    "cw_m": ("Coworking bulanan", "Coworking, monthly", "共享办公（按月）"),
    "dd_h": ("Dedicated Desk", "Dedicated Desk", "固定工位"),
    "dd_p": ("Meja tetap di ruang bersama. Internet, minuman, dan fasilitas komunal termasuk.", "A permanent desk in the shared room. Internet, drinks, and communal facilities included.", "共享空间中的固定工位。含网络、饮品与公共设施。"),
    "dd_m": ("Dedicated desk / bulan", "Dedicated desk / month", "固定工位 / 月"),
    "mt_h": ("Ruang Meeting", "Meeting Room", "会议室"),
    "mt_p": ("Untuk presentasi, wawancara, atau rapat. Dilengkapi layar dan whiteboard, dengan bantuan staf di lokasi. Perlu reservasi.", "For presentations, interviews, or meetings. Screen and whiteboard, with on-site staff help. Booking required.", "适合演示、面试或会议。配备屏幕与白板，现场有工作人员协助。需预约。"),
    "mt_hprice": ("Ruang meeting / jam", "Meeting room / hour", "会议室 / 小时"),
    "ev_h": ("Ruang Acara", "Event Room", "活动场地"),
    "ev_p": ("Untuk training, seminar, atau workshop. Tersedia internet, meja dan kursi, proyektor, flipchart, pengeras suara, dan kelistrikan.", "For training, seminars, or workshops. Internet, tables and chairs, projector, flipchart, sound, and power are available.", "适合培训、研讨会或工作坊。提供网络、桌椅、投影、白板纸、音响与电力。"),
    "ev_ppl": ("mulai / orang", "from / person", "每人起"),
    "fac_h": ("Fasilitas", "Facilities", "设施"),
    "g1": ("Area kerja BOffice", "BOffice work area", "BOffice 办公区"),
    "g2": ("Ruang meeting BOffice", "BOffice meeting room", "BOffice 会议室"),
    "g3": ("Lounge dan coffee bar BOffice", "BOffice lounge and coffee bar", "BOffice 休息区与咖啡吧"),
    "g4": ("Ilustrasi gedung perkantoran", "Office building illustration", "办公楼示意图"),
    "faq_k": ("FAQ kantor", "Office FAQ", "办公常见问题"),
    "fq1q": ("Apakah saya bisa mencoba sebelum berlangganan?", "Can I try before I subscribe?", "订阅前可以试用吗？"),
    "fq1a": ("Ya. Tersedia free trial 1 hari. Coworking bisa langsung datang; ruang meeting dan private office perlu reservasi.", "Yes. A 1-day free trial is available. Walk in for coworking; meeting rooms and private offices need a booking.", "可以。提供 1 天免费试用。共享办公可直接到访；会议室和独立办公室需预约。"),
    "fq2q": ("Apakah BOffice buka setiap hari?", "Is BOffice open every day?", "BOffice 每天都开放吗？"),
    "fq2a": ("Member bulanan mendapat akses 24/7. Untuk non-member, jam mengikuti operasional kantor. Konfirmasikan jam kunjungan via WhatsApp.", "Monthly members get 24/7 access. Non-member hours follow office operations. Confirm visit hours on WhatsApp.", "月度会员可 24/7 使用。非会员按办公时间。到访时间请通过 WhatsApp 确认。"),
    "fq3q": ("Apa fasilitas yang disediakan?", "What facilities are provided?", "提供哪些设施？"),
    "fq3a": ("Wi-Fi cepat, ruang meeting, printing dan scanning, coffee and tea bar, lounge, serta event space.", "Fast Wi-Fi, meeting rooms, printing and scanning, a coffee and tea bar, a lounge, and event space.", "高速 Wi-Fi、会议室、打印扫描、咖啡茶水吧、休息区与活动场地。"),
    # legal
    "leg_title": ("Legalitas Usaha di Bali | Alamat PT/CV, SKDU, MoU, Pendirian PT | BOffice", "Business Legal Setup in Bali | PT/CV Address, SKDU, MoU, PT Setup | BOffice", "巴厘岛公司注册 | PT/CV 地址、SKDU、MoU、PT 设立 | BOffice"),
    "leg_desc": ("Alamat bisnis untuk PT/CV, SKDU dan MoU, serta paket pendirian PT Perorangan, CV, PT PMDN, dan NIB di BOffice Bali.", "Business address for PT/CV, SKDU and MoU, plus PT Perorangan, CV, PT PMDN, and NIB packages at BOffice Bali.", "PT/CV 商业地址、SKDU 与 MoU，以及个人 PT、CV、PT PMDN 与 NIB 套餐。"),
    "leg_h": ("Legalitas usaha, didampingi dari alamat sampai akta", "Business legal setup, from address to deed", "从地址到契约，全程协助公司注册"),
    "leg_lead": ("Paket pendirian sudah termasuk PNBP dan jasa notaris. Alamat Virtual Office dapat dipakai untuk kebutuhan PT/CV.", "Setup packages include government fees (PNBP) and notary. A Virtual Office address can be used for PT/CV needs.", "注册套餐含政府规费（PNBP）与公证费。虚拟办公室地址可用于 PT/CV。"),
    "lg_addr_h": ("Alamat PT/CV", "PT/CV address", "PT/CV 地址"),
    "lg_addr_p": ("Gunakan Virtual Office BOffice sebagai alamat bisnis resmi di Kuta, Denpasar, atau Sanur. Termasuk surat keterangan gedung untuk mendukung legalitas.", "Use a BOffice Virtual Office as the official business address in Kuta, Denpasar, or Sanur. Includes a building letter to support legal filings.", "可将 BOffice 虚拟办公室作为库塔、登巴萨或沙努尔的正式商业地址，并提供楼宇证明以支持法务手续。"),
    "lg_skdu_h": ("SKDU dan MoU", "SKDU and MoU", "SKDU 与 MoU"),
    "lg_skdu_p": ("Setelah data bisnis lengkap, kami bantu proses MoU dan Surat Keterangan Domisili Usaha (SKDU) untuk NIB, izin usaha, dan keperluan legalitas lainnya. Biaya dikonfirmasi saat konsultasi.", "Once business data is complete, we help process the MoU and Surat Keterangan Domisili Usaha (SKDU) for NIB, permits, and other legal needs. Fees are confirmed during consultation.", "资料齐全后，我们协助办理 MoU 与住所证明（SKDU），用于 NIB、营业许可及其他法务事项。费用咨询时确认。"),
    "lg1_h": ("PT Perorangan", "PT Perorangan", "个人有限公司（PT Perorangan）"),
    "lg1_p": ("Badan hukum untuk usaha mikro dan kecil dengan satu pendiri. Termasuk pendampingan pendaftaran dan konsultasi gratis.", "A legal entity for micro and small businesses with one founder. Includes registration help and free consultation.", "适合单一创始人的微小型企业法人。含注册协助与免费咨询。"),
    "promo30": ("PROMO -30%", "PROMO -30%", "优惠 -30%"),
    "lg2_h": ("Pendirian CV", "CV setup", "CV 合伙企业注册"),
    "lg2_p": ("Cocok untuk UMKM dan kontraktor. Nama, akta notaris, SK Kemenkumham, NPWP Badan, NIB, draft surat izin usaha.", "Good for SMEs and contractors. Name check, notary deed, ministry decree, company tax ID, NIB, draft permit letter.", "适合中小企业与承包商。含名称核查、公证契约、批文、公司税号、NIB 与许可草案。"),
    "lg3_h": ("Pendirian PT", "PT setup", "PT 公司注册"),
    "lg3_p": ("PT modal dalam negeri. Nama, akta notaris, SK pengesahan, NPWP Badan dan SKT, NIB, BNRI.", "Domestic-capital PT. Name check, notary deed, approval decree, company tax ID and SKT, NIB, BNRI.", "本国资本 PT。含名称核查、公证契约、批准文件、公司税号与 SKT、NIB、BNRI。"),
    "lg4_h": ("NIB Only", "NIB only", "仅办理 NIB"),
    "lg4_p": ("Nomor Induk Berusaha melalui sistem OSS plus konsultasi gratis.", "Business Identification Number via OSS plus free consultation.", "通过 OSS 办理营业识别号（NIB），含免费咨询。"),
    "from": ("mulai", "from", "起价"),
    "lg_note": ("Layanan legal lainnya tersedia, biaya disesuaikan kebutuhan. Konsultasikan via WhatsApp.", "Other legal services are available; pricing depends on your needs. Ask us on WhatsApp.", "也提供其他法务服务，费用视需求而定。请通过 WhatsApp 咨询。"),
    # keuangan
    "keu_title": ("Keuangan dan Pajak di Bali | Konsultasi, Pembukuan, Laporan | BOffice", "Finance and Tax in Bali | Consultation, Bookkeeping, Reports | BOffice", "巴厘岛财务与税务 | 咨询、记账、报表 | BOffice"),
    "keu_desc": ("Konsultasi pajak, pembukuan, laporan keuangan, NPWP, dan pendampingan Coretax di BOffice Bali.", "Tax consultation, bookkeeping, financial reports, NPWP, and Coretax support at BOffice Bali.", "税务咨询、记账、财务报表、税号与 Coretax 协助。"),
    "keu_h": ("Pajak beres, laporan rapi", "Taxes filed, books in order", "税务办妥，账目清晰"),
    "keu_lead": ("Serahkan pembukuan dan pajak usaha Anda ke tim keuangan BOffice. Ditangani Business Finance Specialist.", "Hand bookkeeping and tax to the BOffice finance team, led by a Business Finance Specialist.", "将记账与税务交给 BOffice 财务团队，由企业财务专家负责。"),
    "fn1": ("Penyusunan laporan keuangan", "Financial statements", "编制财务报表"),
    "fn2": ("Laporan keuangan untuk pelaporan pajak (tanpa PPN)", "Financial report for tax filing (no VAT)", "报税用财务报表（不含增值税）"),
    "fn3": ("Laporan keuangan pajak + faktur PPN (usaha PKP)", "Tax financial report + VAT invoices (PKP)", "税务报表 + 增值税发票（PKP）"),
    "fn4": ("NPWP Badan", "Company tax ID (NPWP Badan)", "公司税号"),
    "fn5": ("NPWP Pribadi", "Personal tax ID (NPWP Pribadi)", "个人税号"),
    "fn6": ("Perubahan data wajib pajak", "Taxpayer data update", "纳税人资料变更"),
    "ks1h": ("Pembukuan dan laporan bulanan", "Bookkeeping and monthly reports", "记账与月度报表"),
    "ks1p": ("Pencatatan transaksi, rekonsiliasi bank, laba rugi, dan neraca.", "Transaction recording, bank reconciliation, profit and loss, and balance sheet.", "记录交易、银行对账、损益表与资产负债表。"),
    "ks2h": ("Konsultasi pajak", "Tax consultation", "税务咨询"),
    "ks2p": ("Diskusi kewajiban pajak usaha, perencanaan yang patuh aturan, dan tanya jawab rutin.", "Discuss tax obligations, compliant planning, and ongoing Q&A.", "梳理纳税义务、合规筹划与日常答疑。"),
    "ks3h": ("SPT Masa dan SPT Tahunan", "Monthly and annual returns", "月度与年度申报"),
    "ks3p": ("Hitung, setor, dan lapor PPh 21, 23, 4 ayat (2), serta PPN bagi usaha PKP.", "Calculate, pay, and file PPh 21, 23, 4(2), plus VAT for PKP businesses.", "计算、缴纳并申报 PPh 21、23、4(2)，PKP 企业另含增值税。"),
    "ks4h": ("Coretax DJP dan SP2DK", "Coretax DJP and SP2DK", "Coretax 与 SP2DK"),
    "ks4p": ("Aktivasi akun, faktur, pelaporan, serta pendampingan saat kantor pajak meminta penjelasan.", "Account activation, invoicing, filing, and support when the tax office asks for explanations.", "账户激活、开票、申报，以及税务局问询时的协助。"),
    "kk_h": ("Paket bulanan", "Monthly packages", "月度套餐"),
    "kk_sub": ("Biaya paket mengikuti jumlah transaksi, karyawan, dan kewajiban pajak. Hubungi kami untuk penawaran.", "Package fees depend on transactions, employees, and tax obligations. Contact us for a quote.", "套餐费用视交易量、员工与纳税义务而定。请联系我们获取报价。"),
    "kk_contact": ("Hubungi kami", "Contact us", "联系我们"),
    "kk1": ("Starter · UMKM dan usaha perorangan", "Starter · SMEs and sole proprietors", "Starter · 小微与个体"),
    "kk2": ("Growth · PT/CV non-PKP dengan karyawan", "Growth · non-VAT PT/CV with staff", "Growth · 有员工的非 PKP 公司"),
    "kk3": ("Pro · usaha PKP", "Pro · VAT-registered businesses", "Pro · PKP 企业"),
    "k_exp": ("Penanggung jawab keuangan", "Finance lead", "财务负责人"),
    # sosmed
    "sos_title": ("Social Media Management + Auto-reply Instagram | BOffice Bali", "Social Media Management + Instagram Auto-reply | BOffice Bali", "社交媒体代运营 + Instagram 自动回复 | BOffice 巴厘岛"),
    "sos_desc": ("Kelola konten Instagram dan kanal lain, plus bonus auto-reply komentar dan DM. Mulai Rp 2.000.000/bulan.", "Manage Instagram and other channels, plus comment and DM auto-reply as a bonus. From Rp 2,000,000/month.", "代运营 Instagram 等平台，并赠送评论与私信自动回复。每月 Rp 2,000,000 起。"),
    "sos_h": ("Tim sosmed lengkap, tanpa rekrut karyawan", "A full social media team, without hiring", "完整社媒团队，无需招聘"),
    "sos_lead": ("Planning, desain, video, posting terjadwal, plus bonus auto-reply komentar dan DM Instagram 24 jam.", "Planning, design, video, scheduled posts, plus 24/7 Instagram comment and DM auto-reply as a bonus.", "规划、设计、视频、定时发布，并赠送 24 小时 Instagram 评论与私信自动回复。"),
    "s_from": ("mulai", "from", "起价"),
    "s_mo": ("/bulan", "/month", "/月"),
    "get1h": ("Content Planning", "Content Planning", "内容规划"),
    "get1p": ("Rencana dan kalender konten bulanan.", "Monthly content plan and calendar.", "每月内容计划与日历。"),
    "get2h": ("Desain konten", "Content design", "内容设计"),
    "get2p": ("Feed, carousel, dan story sesuai brand.", "Feed posts, carousels, and stories that match your brand.", "符合品牌的帖子、轮播与快拍。"),
    "get3h": ("Video konten", "Video content", "视频内容"),
    "get3p": ("Video pendek dan Reels.", "Short videos and Reels.", "短视频与 Reels。"),
    "get4h": ("Posting terjadwal", "Scheduled posting", "定时发布"),
    "get4p": ("Publish rutin ke Instagram dan kanal lain.", "Regular publishing to Instagram and other channels.", "定期发布到 Instagram 及其他平台。"),
    "bon_h": ("Bonus auto-reply komentar dan DM Instagram", "Bonus: Instagram comment and DM auto-reply", "赠品：Instagram 评论与私信自动回复"),
    "bon_p": ("Balasan sesuai konteks, kapan pun pelanggan bertanya. Bonus lain saat mengambil paket: logo dan brand desain senilai Rp 3.000.000 serta website company profile senilai Rp 5.000.000.", "Context-aware replies whenever customers ask. Other bonuses with the plan: logo and brand design worth Rp 3,000,000 and a company profile website worth Rp 5,000,000.", "客户随时提问都有语境回复。购买套餐另赠价值 Rp 3,000,000 的标志与品牌设计，以及价值 Rp 5,000,000 的企业官网。"),
    "b2v": ("senilai", "worth", "价值"),
    # about
    "ab_title": ("Tentang Kami | BOffice PT. Boffice Global Ventura Bali", "About | BOffice PT. Boffice Global Ventura Bali", "关于我们 | BOffice PT. Boffice Global Ventura 巴厘岛"),
    "ab_desc": ("BOffice dikelola PT. Boffice Global Ventura. All in One Business Solutions di Kuta, Denpasar, dan Sanur.", "BOffice is run by PT. Boffice Global Ventura. All in One Business Solutions in Kuta, Denpasar, and Sanur.", "BOffice 由 PT. Boffice Global Ventura 运营，服务库塔、登巴萨与沙努尔。"),
    "ab_h": ("Lebih dari sekadar ruang kerja", "More than a workspace", "不只是办公空间"),
    "ab_lead": ("BOffice lahir untuk menciptakan lingkungan kerja yang mendukung kreativitas, koneksi, dan pertumbuhan bisnis. Kini layanan kami mencakup kantor, legalitas, keuangan dan pajak, serta media sosial.", "BOffice started to create a work environment that supports creativity, connection, and business growth. Our services now cover office, legal setup, finance and tax, and social media.", "BOffice 旨在打造支持创意、连接与业务成长的工作环境。如今服务涵盖办公、法务、财务税务与社交媒体。"),
    "team_h": ("Orang di balik layanan BOffice", "The people behind BOffice", "BOffice 背后的团队"),
    "t1r": ("Spesialis Hukum Bisnis dan Legal", "Business Law and Legal Specialist", "商业法律与法务专家"),
    "t2r": ("Automation dan Digital Marketing Spesialis", "Automation and Digital Marketing Specialist", "自动化与数字营销专家"),
    "t3r": ("Business Finance Specialist", "Business Finance Specialist", "企业财务专家"),
    "t1a": ("Foto Bagus Zuntoro Putro, SH", "Photo of Bagus Zuntoro Putro, SH", "Bagus Zuntoro Putro, SH 照片"),
    "t2a": ("Foto Fatkur Rohman", "Photo of Fatkur Rohman", "Fatkur Rohman 照片"),
    "t3a": ("Foto Hurul Aini Mahmudah, S.Tr.Ak.", "Photo of Hurul Aini Mahmudah, S.Tr.Ak.", "Hurul Aini Mahmudah, S.Tr.Ak. 照片"),
    # promo
    "pr_title": ("Promo BOffice Bali | Trial Coworking, Legal, Bonus Sosmed", "BOffice Bali Promo | Coworking Trial, Legal, Social Bonuses", "BOffice 巴厘岛优惠 | 共享办公试用、法务、社媒赠品"),
    "pr_desc": ("Free trial coworking 1 hari, promo PT Perorangan -30%, dan bonus paket sosial media. Konfirmasi ketersediaan via WhatsApp.", "1-day free coworking trial, PT Perorangan -30% promo, and social media plan bonuses. Confirm availability on WhatsApp.", "共享办公免费试用 1 天、个人 PT 优惠 -30%、社媒套餐赠品。请通过 WhatsApp 确认。"),
    "pr_h": ("Penawaran yang sedang berjalan", "Current offers", "当前优惠"),
    "pr_lead": ("Halaman promo situs lama kosong. Daftar di bawah diambil dari landing BOffice dan beranda boffice.co.id. Semua harga dan masa berlaku perlu dikonfirmasi pemilik.", "The old promo page was empty. The list below comes from the BOffice landing and the boffice.co.id homepage. All prices and validity need owner confirmation.", "旧站优惠页为空。以下内容来自 BOffice 落地页与官网首页。价格与有效期待业主确认。"),
    "pr1h": ("Free trial coworking 1 hari", "1-day free coworking trial", "共享办公免费试用 1 天"),
    "pr1p": ("Rasakan suasana kerja di BOffice sebelum berlangganan. Coworking bisa langsung datang.", "Try working at BOffice before you subscribe. Walk in for coworking.", "订阅前可先体验。共享办公可直接到访。"),
    "pr2h": ("PT Perorangan promo -30%", "PT Perorangan -30% promo", "个人 PT 优惠 -30%"),
    "pr2p": ("Dari Rp 3.000.000 menjadi Rp 2.100.000, termasuk PNBP dan notaris sesuai paket landing.", "From Rp 3,000,000 to Rp 2,100,000, including PNBP and notary as listed on the landing.", "由 Rp 3,000,000 降至 Rp 2,100,000，含落地页所列 PNBP 与公证费。"),
    "pr3h": ("Bonus paket sosial media", "Social media plan bonuses", "社媒套餐赠品"),
    "pr3p": ("Auto-reply komentar dan DM Instagram, logo dan brand desain, serta website company profile saat mengambil paket sosmed.", "Instagram comment and DM auto-reply, logo and brand design, and a company profile website when you take the social plan.", "购买社媒套餐即赠 Instagram 评论与私信自动回复、标志与品牌设计，以及企业官网。"),
    # contact
    "ct_title": ("Kontak BOffice | Kuta, Denpasar, Sanur", "Contact BOffice | Kuta, Denpasar, Sanur", "联系 BOffice | 库塔、登巴萨、沙努尔"),
    "ct_desc": ("Hubungi BOffice di Kuta HQ Jl. Dewi Sartika No. 2, Denpasar Jl. Diponegoro No. 222, dan Sanur Jl. Matahari Terbit No. 18. WhatsApp +62 811-392-146.", "Reach BOffice at Kuta HQ Jl. Dewi Sartika No. 2, Denpasar Jl. Diponegoro No. 222, and Sanur Jl. Matahari Terbit No. 18. WhatsApp +62 811-392-146.", "库塔总部、登巴萨与沙努尔三个地点。WhatsApp +62 811-392-146。"),
    "ct_h": ("Tiga lokasi di Bali", "Three locations in Bali", "巴厘岛三个地点"),
    "ct_lead": ("Kunjungi Kuta HQ, Denpasar, atau Sanur. Untuk reservasi ruang dan konsultasi, hubungi kami di +62 811-392-146.", "Visit Kuta HQ, Denpasar, or Sanur. For room bookings and consultation, reach us at +62 811-392-146.", "欢迎到访库塔总部、登巴萨或沙努尔。预约与咨询请联系 +62 811-392-146。"),
    "ct_kuta_h": ("Kuta HQ", "Kuta HQ", "库塔总部"),
    "ct_dps_h": ("Denpasar", "Denpasar", "登巴萨"),
    "ct_sanur_h": ("Sanur", "Sanur", "沙努尔"),
    "ct_map": ("Buka peta", "Open map", "打开地图"),
    "ct_hours_h": ("Jam operasional", "Hours", "营业时间"),
    "ct_hours_p": ("Member bulanan: akses 24/7. Jam kunjungan non-member perlu dikonfirmasi karena sumber situs lama tidak seragam. Hubungi kami sebelum datang.", "Monthly members: 24/7 access. Non-member visit hours need confirmation because older site sources differ. Contact us before you come.", "月度会员 24/7。非会员到访时间因旧站信息不一致，需先确认。来访前请联系我们。"),
    # blog
    "bl_title": ("Blog BOffice | Artikel Virtual Office dan Bisnis di Bali", "BOffice Blog | Virtual Office and Business Articles in Bali", "BOffice 博客 | 巴厘岛虚拟办公室与商业文章"),
    "bl_desc": ("Indeks artikel dari situs WordPress BOffice. Tautan membuka tulisan asli di boffice.co.id.", "Index of articles from the BOffice WordPress site. Links open the original posts on boffice.co.id.", "BOffice WordPress 文章索引。链接打开 boffice.co.id 原文。"),
    "bl_h": ("Artikel dari blog BOffice", "Articles from the BOffice blog", "来自 BOffice 博客的文章"),
    "bl_lead": ("Daftar ini menautkan ke tulisan yang sudah terbit di WordPress. Artikel baru tetap dikelola di situs lama sampai migrasi selesai.", "This list links to posts already published on WordPress. New articles stay on the current site until migration is complete.", "本列表链接到 WordPress 已发布文章。迁移完成前，新文章仍在原站点管理。"),
    "bl_q": ("Cari judul artikel", "Search article titles", "搜索文章标题"),
    "bl_open": ("Baca di boffice.co.id →", "Read on boffice.co.id →", "在 boffice.co.id 阅读 →"),
    "bl_more": ("Tampilkan lebih banyak", "Show more", "显示更多"),
    "fac_wifi_p": ("Internet cepat dan stabil untuk meeting online maupun unggah berkas.", "Fast, stable internet for online meetings and large uploads.", "网络快速稳定，适合线上会议和大文件上传。"),
    "fac_print_p": ("Akses printer, scanner, dan fotokopi untuk kebutuhan kantor harian.", "Printer, scanner, and copier access for daily office needs.", "提供打印、扫描与复印，满足日常办公。"),
    "fac_coffee_p": ("Kopi dan teh di bar self-service.", "Coffee and tea at the self-service bar.", "自助吧台提供咖啡与茶。"),
    "fac_247_p": ("Member bulanan mendapat akses penuh ke ruang kerja.", "Monthly members get full access to the workspace.", "月度会员可全天使用办公空间。"),
    "crumb_home": ("Beranda", "Home", "首页"),
}


def t(key: str) -> str:
    return S[key][0]


def i18n(key: str) -> str:
    return f'data-i18n="{key}"'


def head(page: str, title_key: str, desc_key: str, canon: str, image: str = "assets/office.webp") -> str:
    title = t(title_key)
    desc = t(desc_key)
    url = "https://boffice.co.id/" + ("" if canon == "index.html" else canon)
    return f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title data-i18n-title="{title_key}">{title}</title>
<meta name="description" content="{desc}" data-i18n-meta="{desc_key}">
<meta property="og:title" content="{title}" data-i18n-meta="{title_key}">
<meta property="og:description" content="{desc}" data-i18n-meta="{desc_key}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://boffice.co.id/assets/office.webp">
<meta name="theme-color" content="#0B1736">
<link rel="canonical" href="{url}">
<link rel="icon" href="assets/favicon.webp" type="image/webp">
<link rel="stylesheet" href="assets/styles.css">
<script src="assets/i18n.js" defer></script>
<script src="assets/site.js" defer></script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"LocalBusiness","name":"BOffice","legalName":"PT. Boffice Global Ventura","slogan":"All in One Business Solutions","url":"https://boffice.co.id/","telephone":"+62811392146","image":"https://boffice.co.id/assets/office.webp","address":[{{"@type":"PostalAddress","streetAddress":"Jl. Dewi Sartika No. 2, Tuban, Kuta","addressLocality":"Badung","addressRegion":"Bali","postalCode":"80361","addressCountry":"ID"}},{{"@type":"PostalAddress","streetAddress":"Jl. Diponegoro No. 222","addressLocality":"Denpasar","addressRegion":"Bali","addressCountry":"ID"}},{{"@type":"PostalAddress","streetAddress":"Jl. Matahari Terbit No. 18","addressLocality":"Sanur","addressRegion":"Bali","addressCountry":"ID"}}]}}</script>
</head>
<body data-page="{page}">
<a class="skip" href="#main" {i18n("skip")}>{t("skip")}</a>
"""


def header(current: str) -> str:
    def cur(name: str) -> str:
        return ' aria-current="page"' if current == name else ""

    return f"""<header class="hd">
<div class="wrap">
<a class="logo" href="index.html"><img src="assets/logo.webp" width="400" height="108" alt="{t("logo_alt")}" data-i18n-attr="alt:logo_alt"></a>
<nav class="nav" aria-label="Menu">
<a href="index.html"{cur("home")} {i18n("nav_home")}>{t("nav_home")}</a>
<details class="drop"><summary {i18n("nav_svc")}>{t("nav_svc")}</summary>
<div class="menu">
<a href="kantor.html" {i18n("nav_kantor")}>{t("nav_kantor")}</a>
<a href="legal.html" {i18n("nav_legal")}>{t("nav_legal")}</a>
<a href="keuangan.html" {i18n("nav_keu")}>{t("nav_keu")}</a>
<a href="sosmed.html" {i18n("nav_sos")}>{t("nav_sos")}</a>
</div></details>
<a href="tentang.html"{cur("about")} {i18n("nav_about")}>{t("nav_about")}</a>
<a href="promo.html"{cur("promo")} {i18n("nav_promo")}>{t("nav_promo")}</a>
<a href="blog.html"{cur("blog")} {i18n("nav_blog")}>{t("nav_blog")}</a>
<a href="kontak.html"{cur("contact")} {i18n("nav_contact")}>{t("nav_contact")}</a>
</nav>
<div class="sp"></div>
<div class="lang" role="group" aria-label="{t("lang_label")}" data-i18n-attr="aria-label:lang_label">
<button type="button" data-lang="id" aria-pressed="true">ID</button>
<button type="button" data-lang="en" aria-pressed="false">EN</button>
<button type="button" data-lang="zh" aria-pressed="false" lang="zh-Hans">中文</button>
</div>
{cta("wa_general", "btn-sm")}
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="mnav" aria-label="{t("menu")}" data-i18n-attr="aria-label:menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">{ICONS["menu"]}</svg></button>
</div>
<nav class="mnav" id="mnav">
<a href="index.html" {i18n("nav_home")}>{t("nav_home")}</a>
<a href="kantor.html" {i18n("nav_kantor")}>{t("nav_kantor")}</a>
<a href="legal.html" {i18n("nav_legal")}>{t("nav_legal")}</a>
<a href="keuangan.html" {i18n("nav_keu")}>{t("nav_keu")}</a>
<a href="sosmed.html" {i18n("nav_sos")}>{t("nav_sos")}</a>
<a href="tentang.html" {i18n("nav_about")}>{t("nav_about")}</a>
<a href="promo.html" {i18n("nav_promo")}>{t("nav_promo")}</a>
<a href="blog.html" {i18n("nav_blog")}>{t("nav_blog")}</a>
<a href="kontak.html" {i18n("nav_contact")}>{t("nav_contact")}</a>
</nav>
</header>
<main id="main">
"""


def footer() -> str:
    return f"""</main>
<footer class="ft"><div class="wrap">
<div>
<img src="assets/logo_white.webp" width="400" height="108" alt="{t("logo_alt")}" data-i18n-attr="alt:logo_alt">
<p {i18n("ft_about")}>{t("ft_about")}</p>
<p><b>PT. Boffice Global Ventura</b><br><span {i18n("tagline")}>{t("tagline")}</span></p>
</div>
<div>
<h4 {i18n("ft_loc")}>{t("ft_loc")}</h4>
<ul>
<li {i18n("loc_kuta")}>{t("loc_kuta")}</li>
<li {i18n("loc_dps")}>{t("loc_dps")}</li>
<li {i18n("loc_sanur")}>{t("loc_sanur")}</li>
</ul>
</div>
<div>
<h4 {i18n("ft_contact")}>{t("ft_contact")}</h4>
<ul>
<li><a href="https://wa.me/62811392146" rel="noopener" target="_blank">+62 811-392-146</a></li>
<li><a href="https://boffice.co.id">boffice.co.id</a></li>
<li><a href="kontak.html" {i18n("nav_contact")}>{t("nav_contact")}</a></li>
</ul>
<h4 style="margin-top:16px" {i18n("ft_pages")}>{t("ft_pages")}</h4>
<ul>
<li><a href="kantor.html" {i18n("nav_kantor")}>{t("nav_kantor")}</a></li>
<li><a href="legal.html" {i18n("nav_legal")}>{t("nav_legal")}</a></li>
<li><a href="keuangan.html" {i18n("nav_keu")}>{t("nav_keu")}</a></li>
<li><a href="sosmed.html" {i18n("nav_sos")}>{t("nav_sos")}</a></li>
<li><a href="blog.html" {i18n("nav_blog")}>{t("nav_blog")}</a></li>
</ul>
</div>
<p class="copy" {i18n("ft_copy")}>{t("ft_copy")}</p>
</div></footer>
<a class="fab" href="https://wa.me/62811392146" data-wa="wa_general" rel="noopener" target="_blank" aria-label="{t("fab_aria")}" data-i18n-attr="aria-label:fab_aria">{WA_ICON}<span>+62 811-392-146</span></a>
</body></html>
"""


def page_hero(title_key: str, lead_key: str, crumb_key: str) -> str:
    return f"""<section class="page-hero"><div class="wrap">
<p class="crumb"><a href="index.html" {i18n("crumb_home")}>{t("crumb_home")}</a> · <span {i18n(crumb_key)}>{t(crumb_key)}</span></p>
<h1 {i18n(title_key)}>{t(title_key)}</h1>
<p class="lead" {i18n(lead_key)}>{t(lead_key)}</p>
<div class="ctas">{cta()}<a class="btn btn-ghost btn-lg" href="kontak.html" {i18n("nav_contact")}>{t("nav_contact")}</a></div>
</div></section>
"""


def final_cta(wa: str = "wa_general") -> str:
    return f"""<section class="final"><div class="wrap">
<h2 {i18n("fin_h")}>{t("fin_h")}</h2>
<p class="sub" {i18n("fin_p")}>{t("fin_p")}</p>
<div class="ctas" style="justify-content:center">{cta(wa, "btn-lg")}</div>
</div></section>
"""


def write(name: str, html: str) -> None:
    (ROOT / name).write_text(html, encoding="utf-8")


def home() -> str:
    cards = [
        ("building", "p_kantor_h", "p_kantor_p", "kantor.html"),
        ("scale", "p_legal_h", "p_legal_p", "legal.html"),
        ("calc", "p_keu_h", "p_keu_p", "keuangan.html"),
        ("share", "p_sos_h", "p_sos_p", "sosmed.html"),
    ]
    card_html = "".join(
        f'<a class="card" href="{href}" style="text-decoration:none;color:inherit">{icon(ic)}<h3 {i18n(h)}>{t(h)}</h3><p {i18n(p)}>{t(p)}</p><p style="margin-top:12px;font-weight:800;color:var(--b)" {i18n("see")}>{t("see")}</p></a>'
        for ic, h, p, href in cards
    )
    return (
        head("home", "home_title", "home_desc", "index.html")
        + header("home")
        + f"""<section class="hero">
<span class="orb orb-a" aria-hidden="true"></span>
<span class="orb orb-b" aria-hidden="true"></span>
<span class="bubble" style="right:42%;top:28px" aria-hidden="true"></span>
<div class="wrap">
<div>
<span class="eyebrow" {i18n("h_eye")}>{t("h_eye")}</span>
<h1 {i18n("h_title")}>{t("h_title")}</h1>
<p class="lead" {i18n("h_lead")}>{t("h_lead")}</p>
<div class="ctas">{cta("wa_general", "btn-lg")}<a class="btn btn-ghost btn-lg" href="#layanan" {i18n("h_more")}>{t("h_more")}</a></div>
<ul class="chips"><li {i18n("chip1")}>{t("chip1")}</li><li {i18n("chip2")}>{t("chip2")}</li><li {i18n("chip3")}>{t("chip3")}</li></ul>
</div>
<div class="hero-img">
<img src="assets/office.webp" width="1200" height="675" fetchpriority="high" alt="{t("h_img_alt")}" data-i18n-attr="alt:h_img_alt">
<div class="hero-card">{icon("msg")}<div><b>All in One Business Solutions</b><span>PT. Boffice Global Ventura · Bali</span></div></div>
</div>
</div></section>
<section id="layanan"><div class="wrap">
<p class="kicker" {i18n("svc_k")}>{t("svc_k")}</p>
<h2 {i18n("svc_h")}>{t("svc_h")}</h2>
<p class="sub" {i18n("svc_sub")}>{t("svc_sub")}</p>
<div class="grid g4">{card_html}</div>
</div></section>
<section class="alt"><div class="wrap">
<p class="kicker" {i18n("nav_kantor")}>{t("nav_kantor")}</p>
<h2 {i18n("kan_h")}>{t("kan_h")}</h2>
<div class="grid g3" style="margin-top:22px">
<div class="card featured"><h3 {i18n("vo_h")}>{t("vo_h")}</h3><p {i18n("vo_p")}>{t("vo_p")}</p><div class="price">{price(4000000, "vo-year")}</div><div class="per" {i18n("per_year")}>{t("per_year")}</div>{cta("wa_vo")}</div>
<div class="card"><h3 {i18n("cw_h")}>{t("cw_h")}</h3><p {i18n("cw_p")}>{t("cw_p")}</p><ul class="plist"><li><span {i18n("cw_d")}>{t("cw_d")}</span><b>{price(50000, "cw-day")}</b></li><li><span {i18n("cw_m")}>{t("cw_m")}</span><b>{price(700000, "cw-month")}</b></li></ul><a class="btn btn-ghost" href="kantor.html#coworking" {i18n("see")}>{t("see")}</a></div>
<div class="card"><h3 {i18n("mt_h")}>{t("mt_h")}</h3><p {i18n("mt_p")}>{t("mt_p")}</p><div class="price">{price(150000, "meeting-hour")}</div><div class="per" {i18n("mt_hprice")}>{t("mt_hprice")}</div><a class="btn btn-ghost" href="kantor.html#meeting" {i18n("see")}>{t("see")}</a></div>
</div>
<p class="note" {i18n("price_note")}>{t("price_note")}</p>
</div></section>
<section class="dark"><div class="wrap">
<p class="kicker" {i18n("how_k")}>{t("how_k")}</p>
<h2 {i18n("how_h")}>{t("how_h")}</h2>
<ol class="steps">
<li class="glass"><h3 {i18n("st1h")}>{t("st1h")}</h3><p {i18n("st1p")}>{t("st1p")}</p></li>
<li class="glass"><h3 {i18n("st2h")}>{t("st2h")}</h3><p {i18n("st2p")}>{t("st2p")}</p></li>
<li class="glass"><h3 {i18n("st3h")}>{t("st3h")}</h3><p {i18n("st3p")}>{t("st3p")}</p></li>
<li class="glass"><h3 {i18n("st4h")}>{t("st4h")}</h3><p {i18n("st4p")}>{t("st4p")}</p></li>
</ol>
</div></section>
"""
        + final_cta()
        + footer()
    )


def kantor() -> str:
    return (
        head("kantor", "kan_title", "kan_desc", "kantor.html")
        + header("kantor")
        + page_hero("kan_h", "kan_lead", "nav_kantor")
        + f"""<section class="alt"><div class="wrap">
<article class="card featured space" id="virtual-office">
{icon("map")}<h2 {i18n("vo_h")}>{t("vo_h")}</h2>
<p {i18n("vo_p")}>{t("vo_p")}</p>
<div class="price">{price(4000000, "vo-year")}</div>
<div class="per" {i18n("per_year")}>{t("per_year")}</div>
<ul class="ticks"><li {i18n("vo_f1")}>{t("vo_f1")}</li><li {i18n("vo_f2")}>{t("vo_f2")}</li><li {i18n("vo_f3")}>{t("vo_f3")}</li><li {i18n("vo_f4")}>{t("vo_f4")}</li><li {i18n("vo_f5")}>{t("vo_f5")}</li><li {i18n("vo_f6")}>{t("vo_f6")}</li></ul>
<ul class="ticks"><li {i18n("loc_kuta")}>{t("loc_kuta")}</li><li {i18n("loc_dps")}>{t("loc_dps")}</li><li {i18n("loc_sanur")}>{t("loc_sanur")}</li></ul>
<div class="ctas" style="margin-top:16px">{cta("wa_vo")}</div>
</article>
<div class="grid g2" style="margin-top:18px">
<article class="card space" id="private-office">{icon("briefcase")}<h2 {i18n("po_h")}>{t("po_h")}</h2><p {i18n("po_p")}>{t("po_p")}</p>
<ul class="plist"><li><span {i18n("po_s")}>{t("po_s")}</span><b>{price(2500000, "po-small-month")}</b></li><li><span {i18n("po_m")}>{t("po_m")}</span><b>{price(3500000, "po-medium-month")}</b></li><li><span {i18n("po_d")}>{t("po_d")}</span><b>{price(200000, "po-medium-day")}</b></li></ul>
<p class="note" {i18n("po_sz")}>{t("po_sz")}</p>{cta("wa_space")}</article>
<article class="card space" id="coworking">{icon("users")}<h2 {i18n("cw_h")}>{t("cw_h")}</h2><p {i18n("cw_p")}>{t("cw_p")}</p>
<ul class="plist"><li><span {i18n("cw_d")}>{t("cw_d")}</span><b>{price(50000, "cw-day")}</b></li><li><span {i18n("cw_m")}>{t("cw_m")}</span><b>{price(700000, "cw-month")}</b></li></ul>{cta("wa_space")}</article>
<article class="card space" id="dedicated-desk">{icon("monitor")}<h2 {i18n("dd_h")}>{t("dd_h")}</h2><p {i18n("dd_p")}>{t("dd_p")}</p>
<div class="price">{price(1000000, "dd-month")}</div><div class="per" {i18n("dd_m")}>{t("dd_m")}</div>{cta("wa_space")}</article>
<article class="card space" id="meeting">{icon("calendar")}<h2 {i18n("mt_h")}>{t("mt_h")}</h2><p {i18n("mt_p")}>{t("mt_p")}</p>
<div class="price">{price(150000, "meeting-hour")}</div><div class="per" {i18n("mt_hprice")}>{t("mt_hprice")}</div>{cta("wa_space")}</article>
<article class="card space" id="acara">{icon("spark")}<h2 {i18n("ev_h")}>{t("ev_h")}</h2><p {i18n("ev_p")}>{t("ev_p")}</p>
<div class="price">{price(100000, "event-person")}</div><div class="per" {i18n("ev_ppl")}>{t("ev_ppl")}</div>{cta("wa_space")}</article>
</div>
<p class="note" {i18n("price_note")}>{t("price_note")}</p>
</div></section>
<section><div class="wrap">
<h2 {i18n("fac_h")}>{t("fac_h")}</h2>
<div class="grid g4" style="margin:18px 0 22px">
<div class="card">{icon("wifi")}<h3>Wi-Fi</h3></div>
<div class="card">{icon("printer")}<h3>Printing &amp; scanning</h3></div>
<div class="card">{icon("coffee")}<h3>Coffee &amp; tea bar</h3></div>
<div class="card">{icon("clock")}<h3>24/7</h3></div>
</div>
<div class="gal">
<img src="assets/office.webp" width="1200" height="675" alt="{t("g1")}" data-i18n-attr="alt:g1">
<img src="assets/meeting.webp" width="1200" height="675" alt="{t("g2")}" data-i18n-attr="alt:g2">
<img src="assets/lounge.webp" width="1200" height="675" alt="{t("g3")}" data-i18n-attr="alt:g3">
<img src="assets/tower.webp" width="1200" height="675" alt="{t("g4")}" data-i18n-attr="alt:g4">
</div>
</div></section>
<section class="alt faq"><div class="wrap">
<p class="kicker" {i18n("faq_k")}>{t("faq_k")}</p>
<details open><summary {i18n("fq1q")}>{t("fq1q")}</summary><p {i18n("fq1a")}>{t("fq1a")}</p></details>
<details><summary {i18n("fq2q")}>{t("fq2q")}</summary><p {i18n("fq2a")}>{t("fq2a")}</p></details>
<details><summary {i18n("fq3q")}>{t("fq3q")}</summary><p {i18n("fq3a")}>{t("fq3a")}</p></details>
</div></section>
"""
        + final_cta("wa_space")
        + footer()
    )


def legal() -> str:
    return (
        head("legal", "leg_title", "leg_desc", "legal.html")
        + header("legal")
        + page_hero("leg_h", "leg_lead", "nav_legal")
        + f"""<section class="alt"><div class="wrap">
<div class="grid g2">
<article class="card">{icon("map")}<h2 {i18n("lg_addr_h")}>{t("lg_addr_h")}</h2><p {i18n("lg_addr_p")}>{t("lg_addr_p")}</p><div class="price">{price(4000000, "vo-year")}</div><div class="per" {i18n("per_year")}>{t("per_year")}</div>{cta("wa_vo")}</article>
<article class="card">{icon("file")}<h2 {i18n("lg_skdu_h")}>{t("lg_skdu_h")}</h2><p {i18n("lg_skdu_p")}>{t("lg_skdu_p")}</p>{cta("wa_legal")}</article>
</div>
<div class="grid g4" style="margin-top:18px">
<article class="card" style="border:2px solid var(--b)"><h3 {i18n("lg1_h")}>{t("lg1_h")}</h3><div><span class="strike">{price(3000000, "pt-perorangan-list")}</span><span class="badge" {i18n("promo30")}>{t("promo30")}</span></div><div class="price">{price(2100000, "pt-perorangan-promo")}</div><p {i18n("lg1_p")}>{t("lg1_p")}</p></article>
<article class="card"><h3 {i18n("lg2_h")}>{t("lg2_h")}</h3><div class="price"><small {i18n("from")}>{t("from")}</small> {price(7000000, "cv-from")}</div><p {i18n("lg2_p")}>{t("lg2_p")}</p></article>
<article class="card"><h3 {i18n("lg3_h")}>{t("lg3_h")}</h3><div class="price"><small {i18n("from")}>{t("from")}</small> {price(8500000, "pt-pmdn-from")}</div><p {i18n("lg3_p")}>{t("lg3_p")}</p></article>
<article class="card"><h3 {i18n("lg4_h")}>{t("lg4_h")}</h3><div class="price"><small {i18n("from")}>{t("from")}</small> {price(3000000, "nib-from")}</div><p {i18n("lg4_p")}>{t("lg4_p")}</p></article>
</div>
<p class="note" {i18n("lg_note")}>{t("lg_note")}</p>
<p class="note" {i18n("price_note")}>{t("price_note")}</p>
<div class="ctas" style="margin-top:16px">{cta("wa_legal", "btn-lg")}</div>
</div></section>
"""
        + final_cta("wa_legal")
        + footer()
    )


def keuangan() -> str:
    return (
        head("keuangan", "keu_title", "keu_desc", "keuangan.html", "assets/meeting.webp")
        + header("keuangan")
        + page_hero("keu_h", "keu_lead", "nav_keu")
        + f"""<section class="alt"><div class="wrap">
<div class="grid g4">
<div class="card">{icon("book")}<h3 {i18n("ks1h")}>{t("ks1h")}</h3><p {i18n("ks1p")}>{t("ks1p")}</p></div>
<div class="card">{icon("msg")}<h3 {i18n("ks2h")}>{t("ks2h")}</h3><p {i18n("ks2p")}>{t("ks2p")}</p></div>
<div class="card">{icon("calc")}<h3 {i18n("ks3h")}>{t("ks3h")}</h3><p {i18n("ks3p")}>{t("ks3p")}</p></div>
<div class="card">{icon("shield")}<h3 {i18n("ks4h")}>{t("ks4h")}</h3><p {i18n("ks4p")}>{t("ks4p")}</p></div>
</div>
<div class="feat" style="margin-top:22px">
<div class="card">
<ul class="plist">
<li><span {i18n("fn1")}>{t("fn1")}</span><b>{price(2500000, "lk-report")}</b></li>
<li><span {i18n("fn2")}>{t("fn2")}</span><b>{price(3000000, "lk-tax-novat")}</b></li>
<li><span {i18n("fn3")}>{t("fn3")}</span><b>{price(4500000, "lk-tax-vat")}</b></li>
<li><span {i18n("fn4")}>{t("fn4")}</span><b>{price(500000, "npwp-badan")}</b></li>
<li><span {i18n("fn5")}>{t("fn5")}</span><b>{price(500000, "npwp-pribadi")}</b></li>
<li><span {i18n("fn6")}>{t("fn6")}</span><b>{price(500000, "npwp-ubah")}</b></li>
</ul>
{cta("wa_fin")}
</div>
<div class="card">
<img src="assets/team-hurul.webp" width="480" height="600" alt="{t("t3a")}" data-i18n-attr="alt:t3a" style="border-radius:16px;aspect-ratio:4/5;object-fit:cover;max-height:280px;width:100%">
<p class="kicker" style="margin-top:14px" {i18n("k_exp")}>{t("k_exp")}</p>
<h3>Hurul Aini Mahmudah, S.Tr.Ak.</h3>
<p {i18n("t3r")}>{t("t3r")}</p>
</div>
</div>
<h2 style="margin-top:36px" {i18n("kk_h")}>{t("kk_h")}</h2>
<p class="sub" {i18n("kk_sub")}>{t("kk_sub")}</p>
<div class="grid g3">
<div class="card"><h3>Starter</h3><p {i18n("kk1")}>{t("kk1")}</p><div class="price" {i18n("kk_contact")}>{t("kk_contact")}</div>{cta("wa_fin")}</div>
<div class="card featured"><h3>Growth</h3><p {i18n("kk2")}>{t("kk2")}</p><div class="price" {i18n("kk_contact")}>{t("kk_contact")}</div>{cta("wa_fin")}</div>
<div class="card"><h3>Pro</h3><p {i18n("kk3")}>{t("kk3")}</p><div class="price" {i18n("kk_contact")}>{t("kk_contact")}</div>{cta("wa_fin")}</div>
</div>
<p class="note" {i18n("price_note")}>{t("price_note")}</p>
</div></section>
"""
        + final_cta("wa_fin")
        + footer()
    )


def sosmed() -> str:
    return (
        head("sosmed", "sos_title", "sos_desc", "sosmed.html", "assets/lounge.webp")
        + header("sosmed")
        + page_hero("sos_h", "sos_lead", "nav_sos")
        + f"""<section class="alt"><div class="wrap">
<div class="card featured" style="margin-bottom:18px">
<p {i18n("s_from")}>{t("s_from")}</p>
<div class="price">{price(2000000, "sosmed-month")}<span {i18n("s_mo")}>{t("s_mo")}</span></div>
{cta("wa_sos", "btn-lg")}
</div>
<div class="grid g4">
<div class="card">{icon("calendar")}<h3 {i18n("get1h")}>{t("get1h")}</h3><p {i18n("get1p")}>{t("get1p")}</p></div>
<div class="card">{icon("spark")}<h3 {i18n("get2h")}>{t("get2h")}</h3><p {i18n("get2p")}>{t("get2p")}</p></div>
<div class="card">{icon("monitor")}<h3 {i18n("get3h")}>{t("get3h")}</h3><p {i18n("get3p")}>{t("get3p")}</p></div>
<div class="card">{icon("share")}<h3 {i18n("get4h")}>{t("get4h")}</h3><p {i18n("get4p")}>{t("get4p")}</p></div>
</div>
</div></section>
<section class="dark"><div class="wrap">
<div class="glass">
{icon("msg")}
<h2 {i18n("bon_h")}>{t("bon_h")}</h2>
<p {i18n("bon_p")}>{t("bon_p")}</p>
<p><span data-confirm="bonus-logo">{price(3000000, "bonus-logo")}</span> · <span data-confirm="bonus-web">{price(5000000, "bonus-web")}</span></p>
</div>
</div></section>
"""
        + final_cta("wa_sos")
        + footer()
    )


def tentang() -> str:
    return (
        head("tentang", "ab_title", "ab_desc", "tentang.html")
        + header("about")
        + page_hero("ab_h", "ab_lead", "nav_about")
        + f"""<section class="alt"><div class="wrap">
<div class="grid g4">
<div class="card">{icon("wifi")}<h3>Wi-Fi</h3><p {i18n("fac_wifi_p")}>{t("fac_wifi_p")}</p></div>
<div class="card">{icon("printer")}<h3>Printing &amp; scanning</h3><p {i18n("fac_print_p")}>{t("fac_print_p")}</p></div>
<div class="card">{icon("coffee")}<h3>Coffee &amp; tea bar</h3><p {i18n("fac_coffee_p")}>{t("fac_coffee_p")}</p></div>
<div class="card">{icon("clock")}<h3>24/7</h3><p {i18n("fac_247_p")}>{t("fac_247_p")}</p></div>
</div>
</div></section>
<section><div class="wrap center">
<h2 {i18n("team_h")}>{t("team_h")}</h2>
<div class="team">
<div class="tm"><img src="assets/team-bagus.webp" width="480" height="600" loading="lazy" alt="{t("t1a")}" data-i18n-attr="alt:t1a"><div><h3>Bagus Zuntoro Putro, SH</h3><p {i18n("t1r")}>{t("t1r")}</p></div></div>
<div class="tm"><img src="assets/team-fatkur.webp" width="480" height="600" loading="lazy" alt="{t("t2a")}" data-i18n-attr="alt:t2a"><div><h3>Fatkur Rohman</h3><p {i18n("t2r")}>{t("t2r")}</p></div></div>
<div class="tm"><img src="assets/team-hurul.webp" width="480" height="600" loading="lazy" alt="{t("t3a")}" data-i18n-attr="alt:t3a"><div><h3>Hurul Aini Mahmudah, S.Tr.Ak.</h3><p {i18n("t3r")}>{t("t3r")}</p></div></div>
</div>
</div></section>
"""
        + final_cta()
        + footer()
    )


def promo() -> str:
    return (
        head("promo", "pr_title", "pr_desc", "promo.html")
        + header("promo")
        + page_hero("pr_h", "pr_lead", "nav_promo")
        + f"""<section class="alt"><div class="wrap">
<div class="grid g3">
<article class="card">{icon("users")}<h3 {i18n("pr1h")}>{t("pr1h")}</h3><p {i18n("pr1p")}>{t("pr1p")}</p></article>
<article class="card">{icon("scale")}<h3 {i18n("pr2h")}>{t("pr2h")}</h3><p {i18n("pr2p")}>{t("pr2p")}</p><div class="price"><span class="strike">{price(3000000, "pt-perorangan-list")}</span>{price(2100000, "pt-perorangan-promo")}</div></article>
<article class="card">{icon("gift")}<h3 {i18n("pr3h")}>{t("pr3h")}</h3><p {i18n("pr3p")}>{t("pr3p")}</p><div class="price">{price(2000000, "sosmed-month")}<span {i18n("s_mo")}>{t("s_mo")}</span></div></article>
</div>
<p class="note" {i18n("price_note")}>{t("price_note")}</p>
</div></section>
"""
        + final_cta()
        + footer()
    )


def kontak() -> str:
    maps = [
        ("ct_kuta_h", "loc_kuta", "https://maps.google.com/?q=Jl.+Dewi+Sartika+No.+2+Tuban+Kuta+Badung+Bali+80361"),
        ("ct_dps_h", "loc_dps", "https://maps.google.com/?q=Jl.+Diponegoro+No.+222+Denpasar+Bali"),
        ("ct_sanur_h", "loc_sanur", "https://maps.google.com/?q=Jl.+Matahari+Terbit+No.+18+Sanur+Bali"),
    ]
    cards = "".join(
        f'<article class="card loc">{icon("map")}<h3 {i18n(h)}>{t(h)}</h3><p {i18n(a)}>{t(a)}</p><p style="margin-top:12px"><a class="maplink" href="{m}" rel="noopener" target="_blank" {i18n("ct_map")}>{t("ct_map")}</a></p></article>'
        for h, a, m in maps
    )
    return (
        head("kontak", "ct_title", "ct_desc", "kontak.html", "assets/tower.webp")
        + header("contact")
        + page_hero("ct_h", "ct_lead", "nav_contact")
        + f"""<section class="alt"><div class="wrap">
<div class="locs">{cards}</div>
<div class="card" style="margin-top:18px">{icon("clock")}<h3 {i18n("ct_hours_h")}>{t("ct_hours_h")}</h3><p {i18n("ct_hours_p")}>{t("ct_hours_p")}</p></div>
<div class="ctas" style="margin-top:18px">{cta("wa_general", "btn-lg")}</div>
</div></section>
"""
        + final_cta()
        + footer()
    )


def blog() -> str:
    posts = json.loads(DATA.read_text(encoding="utf-8"))
    items = []
    for p in posts:
        title = p["title"].replace("&", "&amp;").replace("<", "&lt;")
        excerpt = (p.get("excerpt") or "").replace("&", "&amp;").replace("<", "&lt;")
        search = (p["title"] + " " + excerpt).replace('"', "")
        items.append(
            f'<a class="post" href="{p["url"]}" rel="noopener" target="_blank" data-search="{search}" data-blog-item>'
            f'<time datetime="{p["date"]}">{p["date"]}</time><h3>{title}</h3>'
            f'<p>{excerpt}</p><span {i18n("bl_open")}>{t("bl_open")}</span></a>'
        )
    return (
        head("blog", "bl_title", "bl_desc", "blog.html")
        + header("blog")
        + page_hero("bl_h", "bl_lead", "nav_blog")
        + f"""<section class="alt"><div class="wrap">
<div class="blog-tools"><input id="blog-q" type="search" placeholder="{t("bl_q")}" data-i18n-attr="placeholder:bl_q" aria-label="{t("bl_q")}"></div>
<div class="posts" id="posts">{''.join(items)}</div>
<button class="btn btn-ghost more-btn" type="button" id="blog-more" {i18n("bl_more")}>{t("bl_more")}</button>
</div></section>
"""
        + final_cta()
        + footer()
    )


def write_i18n() -> None:
    payload = {k: list(v) for k, v in S.items()}
    js = "window.BOFFICE_I18N = " + json.dumps(payload, ensure_ascii=False) + ";\n"
    (ROOT / "assets" / "i18n.js").write_text(js, encoding="utf-8")


def write_seo() -> None:
    pages = [
        "index.html",
        "kantor.html",
        "legal.html",
        "keuangan.html",
        "sosmed.html",
        "tentang.html",
        "promo.html",
        "kontak.html",
        "blog.html",
    ]
    urls = []
    for p in pages:
        loc = "https://boffice.co.id/" + ("" if p == "index.html" else p)
        urls.append(f"  <url><loc>{loc}</loc></url>")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n",
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://boffice.co.id/sitemap.xml\n", encoding="utf-8")


def main() -> None:
    write_i18n()
    write("index.html", home())
    write("kantor.html", kantor())
    write("legal.html", legal())
    write("keuangan.html", keuangan())
    write("sosmed.html", sosmed())
    write("tentang.html", tentang())
    write("promo.html", promo())
    write("kontak.html", kontak())
    write("blog.html", blog())
    write_seo()
    print("built", ROOT)


if __name__ == "__main__":
    main()
