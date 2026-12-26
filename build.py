#!/usr/bin/env python3
"""Generates the static usluverse.com site: studio home + Snip & Spa pages (EN at root, TR under /tr/)."""
import os, sys

OUT = sys.argv[1]
EMAIL = "usluverse@gmail.com"
NAME = "Snip &amp; Spa: Salon Tycoon"
SHORT = "Snip &amp; Spa"
DEV = "Usluverse"
GAME = "snip-and-spa/"
DAYS = {"en": "30 days", "tr": "30 gün"}
UPDATED = {"en": "December 17, 2026", "tr": "17 Aralık 2026"}

def todo(t):
    return f'<mark class="todo">[{t}]</mark>'

def LOGO(root, cls='logo'):
    return f'<img class="{cls}" src="{root}assets/usluverse-mark.svg" alt="" width="1404" height="1500">'

ICON = {
 "scissors": '<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="6" cy="17" r="3"/><circle cx="18" cy="17" r="3"/><path d="M8.2 15 19 3M15.8 15 5 3"/></g></svg>',
 "star": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z"/></svg>',
 "moon": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20 15.5A8.5 8.5 0 0 1 8.5 4a8.5 8.5 0 1 0 11.5 11.5z"/></svg>',
 "feather": '<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 4C11 4 6 9 6 18"/><path d="M6 18l-2 2M10 14h6"/><path d="M20 4c0 7-4 12-10 13"/></g></svg>',
}

SALONS = {
 "en": [("Neighborhood Barber", "Your first shop. Start small, dream big."),
        ("Downtown Salon", "Grow with facials and manicures."),
        ("Mall Beauty Studio", "Eight rooms, full service, hundreds of customers."),
        ("Luxury Hotel Spa", "Distinguished guests, distinguished prices."),
        ("Paris Atelier", "On the way to the world's most famous salon."),
        ("Milan Fashion House", "You do the hair for the runway."),
        ("Dubai Palace Salon", "Gold-plated chairs for very important guests."),
        ("Hollywood Star Studio", "You give the final touch before the red carpet.")],
 "tr": [("Mahalle Berberi", "İlk dükkânın. Küçük başla, büyük hayal et."),
        ("Şehir Merkezi Salonu", "Cilt bakımı ve manikür ile büyü."),
        ("AVM Güzellik Stüdyosu", "Sekiz oda, tam hizmet, yüzlerce müşteri."),
        ("Lüks Otel Spa", "Seçkin misafirler, seçkin fiyatlar."),
        ("Paris Atölyesi", "Dünyanın en ünlü salonu olma yolunda."),
        ("Milano Moda Evi", "Podyumun saçını sen yaparsın."),
        ("Dubai Saray Salonu", "Altın kaplama koltuklar, çok özel misafirler."),
        ("Hollywood Yıldız Stüdyosu", "Kırmızı halıdan önce son dokunuş sende.")],
}

T = {
 "en": {
  "gnav": [("", "The game"), ("privacy/", "Privacy"), ("support/", "Support"), ("delete/", "Delete data")],
  "snav": [("", "Games"), ("#contact", "Contact")],
  "other": "TR",
  "tag": "Start with one barber chair. Build a beauty empire.",
  "lead": "Walk the floor, cut hair, clean the rooms, hire staff and keep the queue happy. Then save up and open your next salon.",
  "soon": "Coming soon to the App Store and Google Play",
  "feat": [
   ("scissors", "Barber, hair and spa", "Haircuts, coloring, nails and spa care, all under one roof."),
   ("star", "Eight salons", "From a corner barber shop to a Hollywood star studio."),
   ("moon", "Earns while you sleep", "Your staff keep working while you're away. The till is waiting when you come back."),
   ("feather", "Tiny download", "Quick to download, runs smoothly on most phones and tablets."),
  ],
  "salons_h": "Your road to the red carpet",
  "shots_h": "A peek inside",
  "alt1": "A busy beauty studio with customers and staff",
  "alt2": "The first neighborhood barber shop",
  "alt3": "Upgrading a room",
  "foot_contact": "Contact",
  "s_hi": "Hi, we're Usluverse.",
  "s_lead": "A small independent studio making cozy games for phones. Here's what we're working on right now:",
  "s_game_cta": "Take a look",
  "s_game_desc": "Run your own salon, from one barber chair to eight salons around the world. Barber, hair and spa in one game.",
  "s_soon": "Coming soon",
  "s_contact": "Say hello",
  "s_contact_lead": "Questions, ideas, press or business: we read everything.",
  "s_desc": "Usluverse is a small independent game studio. Our first game is Snip & Spa: Salon Tycoon.",
 },
 "tr": {
  "gnav": [("", "Oyun"), ("privacy/", "Gizlilik"), ("support/", "Destek"), ("delete/", "Veri silme")],
  "snav": [("", "Oyunlar"), ("#contact", "İletişim")],
  "other": "EN",
  "tag": "Tek bir berber koltuğuyla başla, kendi güzellik imparatorluğunu kur.",
  "lead": "Salonda dolaş, saç kes, odaları temizle, personel al, sıradaki müşterileri mutlu et. Sonra biriktir ve yeni salonunu aç.",
  "soon": "Yakında App Store ve Google Play'de",
  "feat": [
   ("scissors", "Berber, kuaför ve spa", "Saç kesimi, boya, manikür ve spa bakımı, hepsi tek çatı altında."),
   ("star", "Sekiz salon", "Mahalle berberinden Hollywood yıldız stüdyosuna."),
   ("moon", "Sen uyurken de kazanır", "Sen yokken personelin çalışmaya devam eder, döndüğünde kasa seni bekler."),
   ("feather", "Minicik indirme", "Hızlıca iner, çoğu telefon ve tablette akıcı çalışır."),
  ],
  "salons_h": "Kırmızı halıya giden yol",
  "shots_h": "İçeriden kareler",
  "alt1": "Müşteri ve personelle dolu bir güzellik stüdyosu",
  "alt2": "İlk mahalle berberi",
  "alt3": "Bir odayı yükseltmek",
  "foot_contact": "İletişim",
  "s_hi": "Merhaba, biz Usluverse.",
  "s_lead": "Telefonlar için keyifli oyunlar yapan küçük, bağımsız bir stüdyoyuz. Şu an üzerinde çalıştığımız oyun:",
  "s_game_cta": "Oyuna göz at",
  "s_game_desc": "Kendi salonunu yönet: tek bir berber koltuğundan dünyanın dört bir yanındaki sekiz salona. Berber, kuaför ve spa tek oyunda.",
  "s_soon": "Yakında",
  "s_contact": "Selam ver",
  "s_contact_lead": "Soru, fikir, basın ya da iş birliği: her mesajı okuyoruz.",
  "s_desc": "Usluverse küçük, bağımsız bir oyun stüdyosu. İlk oyunumuz Snip & Spa: Salon Tycoon.",
 },
}

def page(lang, path, title, body, desc, game=True):
    t = T[lang]
    full = (GAME if game else "") + path
    depth = full.count("/") + (1 if lang == "tr" else 0)
    root = "../" * depth
    langroot = root + ("tr/" if lang == "tr" else "")
    other = root + ("" if lang == "tr" else "tr/") + full
    alt_lang = "tr" if lang == "en" else "en"
    if game:
        base = langroot + GAME
        nav = "".join(f'<a href="{base}{h}"{" aria-current=page" if h == path else ""}>{l}</a>' for h, l in t["gnav"])
        foot_links = " · ".join(f'<a href="{base}{h}">{l}</a>' for h, l in t["gnav"][1:])
        full_title = f"{title} · {SHORT}" if path else NAME
        brand = f'<a class="brand" href="{base}"><span class="game-logo">Snip<b>&amp;</b>Spa</span></a>'
        cls = "game" + (" home" if path == "" else " docpage")
    else:
        nav = "".join(f'<a href="{langroot}{h}"{" aria-current=page" if h == "" else ""}>{l}</a>' for h, l in t["snav"])
        foot_links = f'<a href="{langroot}{GAME}privacy/">{SHORT}: {t["gnav"][1][1]}</a>'
        full_title = title
        brand = f'<a class="brand" href="{langroot}">{LOGO(root)}<span>USLUVERSE</span></a>'
        cls = "studio"
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="{'#1b2a5a' if game else '#050B24'}">
<link rel="alternate" hreflang="{alt_lang}" href="{other}">
<link rel="preload" href="{root}assets/fredoka-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/style.css">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
</head>
<body class="{cls}">
<header class="top"><div class="wrap">
{brand}
<nav>{nav}<a class="lang" href="{other}" hreflang="{alt_lang}" lang="{alt_lang}">{t['other']}</a></nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<p>{"" if not game else f'<a class="made" href="{langroot}">{LOGO(root)} Usluverse Games</a><br>'}© 2026 {DEV} · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p>{foot_links}</p>
</div></footer>
<script>
  window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};
</script>
<script defer src="/_vercel/insights/script.js"></script>
<script>
  window.si = window.si || function () {{ (window.siq = window.siq || []).push(arguments); }};
</script>
<script defer src="/_vercel/speed-insights/script.js"></script>
</body>
</html>
"""

def studio(lang):
    t = T[lang]
    root = "../" if lang == "tr" else ""
    body = f"""<section class="wrap s-intro">
<h1>{t['s_hi']}</h1>
<p>{t['s_lead']}</p>
</section>
<section class="wrap">
<a class="s-game" href="{GAME}">
<div class="s-art"><img src="{root}assets/shot-salon.jpg" alt="{t['alt1']}" width="540" height="1173"><img src="{root}assets/shot-start.jpg" alt="{t['alt2']}" width="540" height="1174"></div>
<div class="s-copy"><span class="pill">{t['s_soon']}</span><h2><span class="game-logo big">Snip<b>&amp;</b>Spa</span><small>Salon Tycoon</small></h2><p>{t['s_game_desc']}</p><span class="gold-btn">{t['s_game_cta']}</span></div>
</a>
</section>
<section class="wrap s-contact" id="contact">
<h2>{t['s_contact']}</h2>
<p>{t['s_contact_lead']}<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</section>
"""
    return page(lang, "", "Usluverse · Games", body, t["s_desc"], game=False)

def home(lang):
    t = T[lang]
    root = "../../" if lang == "tr" else "../"
    feats = "".join(f'<li><span class="ico">{ICON[i]}</span><h3>{a}</h3><p>{b}</p></li>' for i, a, b in t["feat"])
    salons = "".join(f'<li><span class="num">{n}</span><div><h3>{a}</h3><p>{b}</p></div></li>' for n, (a, b) in enumerate(SALONS[lang], 1))
    body = f"""<section class="hero"><div class="wrap hero-grid">
<div class="hero-copy">
<h1><span class="game-logo huge">Snip<b>&amp;</b>Spa</span><span class="sub">Salon Tycoon</span></h1>
<p class="tag">{t['tag']}</p>
<p class="lead">{t['lead']}</p>
<p class="gold-btn static">{t['soon']}</p>
</div>
<div class="phone"><img src="{root}assets/shot-salon.jpg" alt="{t['alt1']}" width="540" height="1173"></div>
</div></section>
<div class="floor" aria-hidden="true"></div>
<section class="wrap"><ul class="features">{feats}</ul></section>
<section class="salons"><div class="wrap">
<h2>{t['salons_h']}</h2>
<ol class="road">{salons}</ol>
</div></section>
<section class="wrap shots">
<h2>{t['shots_h']}</h2>
<div class="shot-row">
<img src="{root}assets/shot-start.jpg" alt="{t['alt2']}" width="540" height="1174" loading="lazy">
<img src="{root}assets/shot-salon.jpg" alt="{t['alt1']}" width="540" height="1173" loading="lazy">
<img src="{root}assets/shot-upgrade.jpg" alt="{t['alt3']}" width="540" height="1170" loading="lazy">
</div>
</section>
"""
    return page(lang, "", NAME, body, t["tag"])

def write(lang, path, html):
    d = os.path.join(OUT, "tr" if lang == "tr" else "", path)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)

# ---------------- privacy ----------------
def privacy(lang):
    del_link = "../delete/"
    if lang == "tr":
        b = f"""<article class="wrap doc">
<h1>Gizlilik Politikası</h1>
<p class="meta">Son güncelleme: {UPDATED['tr']}</p>
<p><strong>Uygulama:</strong> {NAME}<br><strong>Geliştirici:</strong> {DEV}<br>
<strong>İletişim:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a><br>
<strong>Hesap ve veri silme talebi (web):</strong> <a href="{del_link}">Veri silme sayfası</a></p>

<h2>Topladığımız veriler</h2>
<p>{SHORT} adınızı, e-postanızı, telefonunuzu, hassas konumunuzu, rehberinizi veya fotoğraflarınızı istemez ve toplamaz.</p>
<ul>
<li><strong>Oyun ilerlemesi</strong> (para, seviye, salonlar, görevler, başarımlar) cihazınızda saklanır. Ayrıca, cihaz değiştirdiğinizde ilerlemeniz kaybolmasın diye Unity Gaming Services'in <strong>Cloud Save</strong> hizmetine yedeklenir.</li>
<li><strong>Oyuncu kimliği:</strong> Bulut yedeği için Unity <strong>Authentication</strong> hizmeti size otomatik olarak anonim bir oyuncu kimliği verir. Sizden giriş istenmez.</li>
<li><strong>Kullanıcı adı ve şifre (isteğe bağlı):</strong> "Kaydımı koru" seçeneğini kullanırsanız belirlediğiniz kullanıcı adı ve şifre, kaydınızı başka cihazda (Android, iPhone, iPad) almanız için Unity Authentication'da saklanır. Şifrenizi biz göremeyiz. Kullanıcı adınız başka oyunculara gösterilmez.</li>
<li>Unity bu hizmetleri çalıştırırken IP adresinizden kaba konum ve tanı bilgisi işleyebilir.</li>
<li>Oyun içi olay kayıtları yalnızca cihazınızda tutulur, bize gönderilmez.</li>
<li>Dil, ses, bildirim ve reklam tercihleriniz yalnızca cihazınızda tutulur.</li>
</ul>

<h2>Reklamlar</h2>
<p>Oyun, reklam göstermek için Unity LevelPlay reklam uyumlulaştırma hizmetini ve Unity Ads ile ironSource Ads reklam ağlarını kullanır. Ödüllü reklamlar yalnızca siz izlemeyi seçtiğinizde gösterilir; ara reklamlar seyrek gösterilir ve herhangi bir satın alım yaptığınızda kapanır.</p>
<p>LevelPlay ve reklam ağları reklam sunmak, ölçmek ve dolandırıcılığı önlemek için cihazınızın reklam kimliği (Android'de; iPhone'da yalnızca izin verirseniz IDFA), IP adresi (kaba konum), cihaz modeli, işletim sistemi, dil, reklam etkileşimleri ve tanı bilgileri gibi verileri toplayabilir. Bu verilerin işlenmesi ilgili şirketlerin kendi politikalarına tabidir:</p>
<ul>
<li>Unity: <a href="https://unity.com/legal/privacy-policy">https://unity.com/legal/privacy-policy</a></li>
<li>Google: <a href="https://policies.google.com/privacy">https://policies.google.com/privacy</a></li>
<li>Apple: <a href="https://www.apple.com/legal/privacy/">https://www.apple.com/legal/privacy/</a></li>
</ul>
<p><strong>Reklam tercihi:</strong> Oyun, eğitim bittiğinde reklamların ilgi alanlarınıza göre kişiselleştirilip kişiselleştirilmeyeceğini sorar. Karar verene kadar reklamlar kişiselleştirilmez. Kararınızı istediğiniz zaman oyunda AYARLAR &gt; REKLAM TERCİHLERİ bölümünden değiştirebilirsiniz.</p>
<p>Android: reklam kişiselleştirmesini cihazınızın Ayarlar &gt; Google &gt; Reklamlar bölümünden kapatabilir veya reklam kimliğinizi silebilirsiniz.</p>
<p>iPhone/iPad: Reklam tercihinde kişiselleştirmeye izin verdiyseniz, oyun bir süre oynadıktan sonra iPhone'un uygulamalar arası izleme izni (App Tracking Transparency) penceresini bir kez gösterir. İzin verirseniz reklam kimliğiniz (IDFA) reklam ortaklarıyla ilgili reklam göstermek ve reklamları ölçmek için paylaşılır. İzin vermezseniz IDFA okunmaz ve oyunun hiçbir özelliği kapanmaz. Kararınızı iPhone Ayarlar &gt; Gizlilik ve Güvenlik &gt; İzleme bölümünden değiştirebilirsiniz.</p>

<h2>ABD'de yaşayanlar için: kişisel bilgilerin satılması veya paylaşılması</h2>
<p>Bazı ABD eyaletlerinin yasaları (ör. Kaliforniya CCPA/CPRA), reklam ortaklarıyla yapılan veri paylaşımını "satma" veya "çapraz bağlamlı davranışsal reklam için paylaşma" sayabilir. Yukarıda anılan reklam verileri (cihaz kimliği, kaba konum, reklam etkileşimleri, satın alma bilgisi) reklam sunmak için Unity'ye ve reklam ağlarına iletilir.</p>
<ul>
<li><strong>Varsayılan:</strong> Reklam tercihinizi bildirene kadar, ve "KİŞİSELLEŞTİRİLMESİN" seçerseniz, oyun reklam altyapısına sizin <strong>satma/paylaşmadan çıktığınızı</strong> bildirir. Reklam görmeye devam edersiniz, ancak reklamlar kişiselleştirilmez.</li>
<li><strong>Tercihinizi değiştirmek:</strong> Oyunda AYARLAR &gt; REKLAM TERCİHLERİ. "KİŞİSELLEŞTİRİLSİN" seçerseniz bu paylaşıma izin vermiş olursunuz; istediğiniz zaman geri alabilirsiniz.</li>
<li>Hassas kişisel bilgi toplamayız. 16 yaşından küçük olduğunu bildiğimiz kişilerin bilgilerini satmayız veya paylaşmayız.</li>
<li>Bilgilerinize erişme, düzeltilmesini veya silinmesini isteme haklarınızı yukarıdaki iletişim adresinden kullanabilirsiniz; bu haklarınızı kullandığınız için size farklı davranılmaz. Talepleri {DAYS['tr']} içinde yanıtlarız. Hesabın size ait olduğunu doğrulamak için oyunda kullandığınız kullanıcı adını isteriz.</li>
</ul>

<h2>Uygulama içi satın alma</h2>
<p>İsteğe bağlı satın alımların ödemesi tamamen Google Play (Android) veya Apple App Store (iPhone, iPad) tarafından yürütülür. Kart veya ödeme bilgilerinize erişmeyiz. Satın alımlarınız her mağazanın kendi "Satın Alımları Geri Yükle" özelliğiyle geri gelir; bir mağazada yapılan satın alım diğer mağazaya taşınmaz.</p>

<h2>Bildirimler</h2>
<p>İzin verirseniz oyun, cihazınızda yerel olarak planlanan hatırlatma bildirimleri gönderir (ör. kasanız dolduğunda, hafta sonu etkinliği başladığında). Gece 22:00–09:00 arasında ve günde birden fazla bildirim gönderilmez. Bildirimler sunucu üzerinden gönderilmez ve hiçbir veri paylaşılmaz.</p>

<h2>Verilerin saklanması ve silinmesi</h2>
<ul>
<li><strong>Bulut kaydı ve hesap:</strong> Oyunda AYARLAR &gt; BULUT KAYIT &gt; HESABI SİL ile hesabınızı ve buluttaki kaydınızı kalıcı olarak silebilirsiniz. Oyunu kaldırdıysanız <a href="{del_link}">veri silme sayfasından</a> silme talebinde bulunabilirsiniz. Talepler {DAYS['tr']} içinde yerine getirilir.</li>
<li><strong>Cihazdaki kayıt:</strong> Uygulamayı kaldırarak veya uygulama verilerini temizleyerek silebilirsiniz.</li>
<li>Bulut kaydı, hesabınızı silene kadar saklanır.</li>
<li>Reklam verileri için cihazınızın reklam ayarlarını ve ilgili şirketlerin politikalarındaki talep yollarını kullanabilirsiniz.</li>
</ul>

<h2>Çocuklar</h2>
<p>Oyun 13 yaş ve üzeri genel kitleye yöneliktir. 13 yaşın altındaki çocuklardan bilerek kişisel veri toplamayız. Bir ebeveyn veya vasi olarak endişeniz varsa yukarıdaki adrese yazabilirsiniz.</p>

<h2>Değişiklikler</h2>
<p>Bu politika güncellenirse yeni tarih yukarıya yazılır.</p>
</article>"""
        return page("tr", "privacy/", "Gizlilik Politikası", b, f"{SHORT} gizlilik politikası")
    b = f"""<article class="wrap doc">
<h1>Privacy Policy</h1>
<p class="meta">Last updated: {UPDATED['en']}</p>
<p><strong>App:</strong> {NAME}<br><strong>Developer:</strong> {DEV}<br>
<strong>Contact:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a><br>
<strong>Account and data deletion requests (web):</strong> <a href="{del_link}">Data deletion page</a></p>

<h2>Data we collect</h2>
<p>{SHORT} does not ask for or collect your name, email address, phone number, precise location, contacts or photos.</p>
<ul>
<li><strong>Game progress</strong> (money, level, salons, quests, achievements) is stored on your device. It is also backed up to Unity Gaming Services' <strong>Cloud Save</strong> so you don't lose your progress when you change devices.</li>
<li><strong>Player ID:</strong> For the cloud backup, Unity's <strong>Authentication</strong> service automatically gives you an anonymous player ID. You are not asked to sign in.</li>
<li><strong>Username and password (optional):</strong> If you use the "PROTECT MY SAVE" option, the username and password you choose are stored in Unity Authentication so you can load your save on another device (Android, iPhone, iPad). We cannot see your password. Your username is not shown to other players.</li>
<li>While running these services, Unity may process coarse location derived from your IP address and diagnostic information.</li>
<li>In-game event logs are kept only on your device and are not sent to us.</li>
<li>Your language, sound, notification and ad preferences are kept only on your device.</li>
</ul>

<h2>Advertising</h2>
<p>The game uses the Unity LevelPlay ad mediation service and the Unity Ads and ironSource Ads ad networks to show ads. Rewarded ads are shown only when you choose to watch them; interstitial ads are shown rarely and are turned off once you make any purchase.</p>
<p>LevelPlay and ad networks may collect data such as your device's advertising ID (on Android; on iPhone the IDFA, only if you allow tracking), IP address (coarse location), device model, operating system, language, ad interactions and diagnostic information to serve and measure ads and to prevent fraud. This processing is governed by those companies' own policies:</p>
<ul>
<li>Unity: <a href="https://unity.com/legal/privacy-policy">https://unity.com/legal/privacy-policy</a></li>
<li>Google: <a href="https://policies.google.com/privacy">https://policies.google.com/privacy</a></li>
<li>Apple: <a href="https://www.apple.com/legal/privacy/">https://www.apple.com/legal/privacy/</a></li>
</ul>
<p><strong>Ad preference:</strong> When the tutorial ends, the game asks whether ads may be personalized to your interests. Until you decide, ads are not personalized. You can change your choice at any time in the game under SETTINGS &gt; AD PREFERENCES.</p>
<p>Android: you can turn off ad personalization or delete your advertising ID in your device's Settings &gt; Google &gt; Ads.</p>
<p>iPhone/iPad: If you allowed personalized ads in your ad preference, after you have played for a while the game shows the iPhone App Tracking Transparency prompt once. If you allow it, your advertising identifier (IDFA) is shared with advertising partners to show relevant ads and measure them. If you don't, the IDFA is not read and no game feature is turned off. You can change your choice in iPhone Settings &gt; Privacy &amp; Security &gt; Tracking.</p>

<h2>For US residents: sale or sharing of personal information</h2>
<p>Laws in some US states (e.g. California's CCPA/CPRA) may treat data sharing with advertising partners as a "sale" or as "sharing for cross-context behavioral advertising". The advertising data described above (device identifier, coarse location, ad interactions, purchase information) is sent to Unity and ad networks to serve ads.</p>
<ul>
<li><strong>Default:</strong> Until you state your ad preference, and if you choose "DON'T PERSONALIZE", the game tells the ad system that you have <strong>opted out of sale/sharing</strong>. You will still see ads, but they will not be personalized.</li>
<li><strong>Changing your choice:</strong> In the game, SETTINGS &gt; AD PREFERENCES. Choosing "PERSONALIZE ADS" allows this sharing; you can withdraw it at any time.</li>
<li>We do not collect sensitive personal information. We do not sell or share the information of people we know to be under 16.</li>
<li>You can exercise your rights to access, correct or delete your information through the contact address above; you will not be treated differently for exercising these rights. We respond to requests within {DAYS['en']}. To confirm the account is yours, we ask for the username you use in the game.</li>
</ul>

<h2>In-app purchases</h2>
<p>Payment for optional purchases is handled entirely by Google Play (Android) or the Apple App Store (iPhone, iPad). We have no access to your card or payment details. Purchases can be restored with each store's own "Restore Purchases" feature; a purchase made in one store does not carry over to the other.</p>

<h2>Notifications</h2>
<p>If you allow it, the game sends reminder notifications scheduled locally on your device (e.g. when your till is full or a weekend event starts). No notifications are sent between 22:00 and 09:00, and no more than one per day. Notifications are not sent through a server and no data is shared.</p>

<h2>Data retention and deletion</h2>
<ul>
<li><strong>Cloud save and account:</strong> You can permanently delete your account and cloud save in the game under SETTINGS &gt; CLOUD SAVE &gt; DELETE ACCOUNT. If you have uninstalled the game, you can request deletion on the <a href="{del_link}">data deletion page</a>. Requests are completed within {DAYS['en']}.</li>
<li><strong>Save on your device:</strong> You can delete it by uninstalling the app or clearing its data.</li>
<li>The cloud save is kept until you delete your account.</li>
<li>For advertising data, use your device's ad settings and the request options in the respective companies' policies.</li>
</ul>

<h2>Children</h2>
<p>The game is intended for a general audience aged 13 and over. We do not knowingly collect personal data from children under 13. If you are a parent or guardian with concerns, you can write to the address above.</p>

<h2>Changes</h2>
<p>If this policy is updated, the new date is shown at the top.</p>
<p class="meta">This English version is a translation of the Turkish policy.</p>
</article>"""
    return page("en", "privacy/", "Privacy Policy", b, f"{SHORT} privacy policy")

# ---------------- support ----------------
def support(lang):
    if lang == "tr":
        b = f"""<article class="wrap doc">
<h1>Destek</h1>
<p>Bir sorun mu yaşıyorsun, ya da bir önerin mi var? Bize <a href="mailto:{EMAIL}?subject=Snip%20%26%20Spa%20destek">{EMAIL}</a> adresinden yaz. Yazarken cihaz modelini, işletim sistemi sürümünü ve sorunu kısaca anlatman işimizi hızlandırır.</p>
<h2>Sık sorulan sorular</h2>
<h3>Telefonumu değiştirdim, ilerlemem ne olacak?</h3>
<p>İlerlemen buluta otomatik yedeklenir. Başka bir cihazda (Android, iPhone veya iPad) devam etmek için önce eski cihazda AYARLAR &gt; BULUT KAYIT bölümünden <strong>KAYDIMI KORU</strong> ile bir kullanıcı adı ve şifre belirle, sonra yeni cihazda aynı bilgilerle giriş yap.</p>
<h3>Satın aldığım ürün görünmüyor.</h3>
<p>Oyunun ayarlarındaki "Satın Alımları Geri Yükle" seçeneğini kullan. Satın alımlar yalnızca yapıldıkları mağazada geri gelir: Google Play'de alınan bir ürün App Store'a taşınmaz, tersi de geçerli. Ödeme ve iade işlemleri Google Play veya Apple tarafından yürütülür.</p>
<h3>Reklamları nasıl azaltırım?</h3>
<p>Ödüllü reklamlar yalnızca sen izlemeyi seçtiğinde gösterilir. Ara reklamlar seyrektir ve herhangi bir satın alım yaptığında kapanır. Reklamların kişiselleştirilmesini AYARLAR &gt; REKLAM TERCİHLERİ bölümünden değiştirebilirsin.</p>
<h3>Bildirimleri nasıl kapatırım?</h3>
<p>Oyunun ayarlarından ya da cihazının bildirim ayarlarından kapatabilirsin.</p>
<h3>Hesabımı ve verilerimi nasıl silerim?</h3>
<p>Oyunda AYARLAR &gt; BULUT KAYIT &gt; HESABI SİL. Oyunu kaldırdıysan <a href="../delete/">veri silme sayfasına</a> bak.</p>
<p class="meta">Gizlilikle ilgili ayrıntılar için <a href="../privacy/">gizlilik politikası</a>.</p>
</article>"""
        return page("tr", "support/", "Destek", b, f"{SHORT} destek ve sık sorulan sorular")
    b = f"""<article class="wrap doc">
<h1>Support</h1>
<p>Having a problem, or have an idea? Write to us at <a href="mailto:{EMAIL}?subject=Snip%20%26%20Spa%20support">{EMAIL}</a>. Including your device model, OS version and a short description of the problem helps us answer faster.</p>
<h2>Frequently asked questions</h2>
<h3>I changed my phone. What happens to my progress?</h3>
<p>Your progress is backed up to the cloud automatically. To continue on another device (Android, iPhone or iPad), first set a username and password with "PROTECT MY SAVE" under SETTINGS &gt; CLOUD SAVE on your old device, then sign in with the same details on the new one.</p>
<h3>A purchase is missing.</h3>
<p>Use "Restore Purchases" in the game's settings. Purchases are restored only in the store where they were made: an item bought on Google Play does not carry over to the App Store, and vice versa. Payments and refunds are handled by Google Play or Apple.</p>
<h3>How can I see fewer ads?</h3>
<p>Rewarded ads only play when you choose to watch them. Interstitial ads are rare and are turned off once you make any purchase. You can change ad personalization under SETTINGS &gt; AD PREFERENCES.</p>
<h3>How do I turn off notifications?</h3>
<p>In the game's settings, or in your device's notification settings.</p>
<h3>How do I delete my account and data?</h3>
<p>In the game: SETTINGS &gt; CLOUD SAVE &gt; DELETE ACCOUNT. If you have uninstalled the game, see the <a href="../delete/">data deletion page</a>.</p>
<p class="meta">For privacy details, see the <a href="../privacy/">privacy policy</a>.</p>
</article>"""
    return page("en", "support/", "Support", b, f"{SHORT} support and FAQ")

# ---------------- delete ----------------
def delete(lang):
    if lang == "tr":
        mail = f"mailto:{EMAIL}?subject=Snip%20%26%20Spa%20veri%20silme%20talebi"
        b = f"""<article class="wrap doc">
<h1>Hesap ve veri silme</h1>
<p>Bu sayfa, {DEV} tarafından geliştirilen <strong>{NAME}</strong> oyunundaki hesabını ve verilerini nasıl sildirebileceğini anlatır.</p>
<h2>1. Oyunun içinden (en hızlı yol)</h2>
<ol>
<li>Oyunu aç ve <strong>AYARLAR</strong>'a gir.</li>
<li><strong>BULUT KAYIT</strong> bölümünü aç.</li>
<li><strong>HESABI SİL</strong>'e dokun ve onayla.</li>
</ol>
<p>HESABI SİL düğmesi, aynı ekrandaki <strong>KAYDIMI KORU</strong> ile bir kullanıcı adı belirledikten sonra görünür.</p>
<p>Hesabın ve buluttaki kaydın hemen ve kalıcı olarak silinir.</p>
<h2>2. Oyunu kaldırdıysan: e-posta ile</h2>
<p><a href="{mail}">{EMAIL}</a> adresine "Veri silme talebi" konulu bir e-posta gönder. E-postaya şunları yaz:</p>
<ul>
<li><strong>KAYDIMI KORU</strong> ile belirlediğin <strong>kullanıcı adı</strong>,</li>
<li>oyunu hangi platformda oynadığın (Android, iPhone, iPad).</li>
</ul>
<p>Kullanıcı adı belirlemediysen hesabın anonimdir ve bize hangi kaydın sana ait olduğunu gösteren bir bilgi yoktur. Bu yüzden anonim bir kaydı senin adına bulup silemeyiz. Anonim kayıt yalnızca oyun ilerlemesini içerir; adını, e-postanı veya başka bir kişisel bilgini içermez.</p>
<p>Talebin {DAYS['tr']} içinde yerine getirilir ve sana e-postayla bilgi verilir.</p>
<h2>Silinen veriler</h2>
<ul>
<li>Unity Authentication'daki oyuncu hesabın (anonim oyuncu kimliği, varsa kullanıcı adı ve şifre),</li>
<li>Unity Cloud Save'deki oyun kaydın (para, seviye, salonlar, görevler, başarımlar).</li>
</ul>
<h2>Silinmeyen veya bizim silemediğimiz veriler</h2>
<ul>
<li><strong>Cihazındaki kayıt:</strong> uygulamayı kaldırarak ya da uygulama verilerini temizleyerek sen silersin.</li>
<li><strong>Satın alma kayıtları:</strong> Google Play ve Apple'da tutulur, ilgili mağazanın kurallarına tabidir.</li>
<li><strong>Reklam verileri:</strong> reklam ağlarında tutulur; cihazının reklam ayarlarını ve <a href="https://unity.com/legal/privacy-policy">Unity'nin gizlilik politikasındaki</a> talep yollarını kullanabilirsin.</li>
</ul>
<p class="meta">Ayrıntılar: <a href="../privacy/">gizlilik politikası</a>.</p>
</article>"""
        return page("tr", "delete/", "Hesap ve veri silme", b, f"{SHORT} hesap ve veri silme talebi")
    mail = f"mailto:{EMAIL}?subject=Snip%20%26%20Spa%20data%20deletion%20request"
    b = f"""<article class="wrap doc">
<h1>Account and data deletion</h1>
<p>This page explains how to delete your account and data in <strong>{NAME}</strong>, developed by {DEV}.</p>
<h2>1. In the game (fastest)</h2>
<ol>
<li>Open the game and go to <strong>SETTINGS</strong>.</li>
<li>Open <strong>CLOUD SAVE</strong>.</li>
<li>Tap <strong>DELETE ACCOUNT</strong> and confirm.</li>
</ol>
<p>The DELETE ACCOUNT button appears once you have set a username with <strong>PROTECT MY SAVE</strong> on the same screen.</p>
<p>Your account and cloud save are deleted immediately and permanently.</p>
<h2>2. If you have uninstalled the game: by email</h2>
<p>Send an email with the subject "Data deletion request" to <a href="{mail}">{EMAIL}</a>, including:</p>
<ul>
<li>the <strong>username</strong> you set with <strong>PROTECT MY SAVE</strong>,</li>
<li>the platform you played on (Android, iPhone, iPad).</li>
</ul>
<p>If you never set a username, your account is anonymous and we have no information that links a save to you. This means we cannot find and delete an anonymous save on your behalf. An anonymous save contains only game progress, not your name, email or any other personal information.</p>
<p>Your request will be completed within {DAYS['en']} and we will confirm by email.</p>
<h2>Data that is deleted</h2>
<ul>
<li>Your player account in Unity Authentication (anonymous player ID, plus username and password if set),</li>
<li>Your game save in Unity Cloud Save (money, level, salons, quests, achievements).</li>
</ul>
<h2>Data that is not deleted, or that we cannot delete</h2>
<ul>
<li><strong>The save on your device:</strong> you delete it by uninstalling the app or clearing its data.</li>
<li><strong>Purchase records:</strong> kept by Google Play and Apple under their own rules.</li>
<li><strong>Advertising data:</strong> held by ad networks; use your device's ad settings and the request options in <a href="https://unity.com/legal/privacy-policy">Unity's privacy policy</a>.</li>
</ul>
<p class="meta">Details: <a href="../privacy/">privacy policy</a>.</p>
</article>"""
    return page("en", "delete/", "Account and data deletion", b, f"{SHORT} account and data deletion request")

for lang in ("en", "tr"):
    write(lang, "", studio(lang))
    write(lang, "snip-and-spa", home(lang))
    write(lang, "snip-and-spa/privacy", privacy(lang))
    write(lang, "snip-and-spa/support", support(lang))
    write(lang, "snip-and-spa/delete", delete(lang))
print("ok")
