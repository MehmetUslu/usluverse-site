#!/usr/bin/env python3
"""Generates the static usluverse.com site: studio home + game pages (Snip & Spa, Penguin Rush) (EN at root, TR under /tr/)."""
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
  "s_lead": "A small independent studio making cozy games for phones. These are the games we're working on right now:",
  "s_game_cta": "Take a look",
  "s_game_desc": "Run your own salon, from one barber chair to eight salons around the world. Barber, hair and spa in one game.",
  "s_soon": "Coming soon",
  "s_contact": "Say hello",
  "s_contact_lead": "Questions, ideas, press or business: we read everything.",
  "s_desc": "Usluverse is a small independent game studio. Our games are Snip & Spa: Salon Tycoon and Penguin Rush.",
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
  "s_lead": "Telefonlar için keyifli oyunlar yapan küçük, bağımsız bir stüdyoyuz. Şu an üzerinde çalıştığımız oyunlar:",
  "s_game_cta": "Oyuna göz at",
  "s_game_desc": "Kendi salonunu yönet: tek bir berber koltuğundan dünyanın dört bir yanındaki sekiz salona. Berber, kuaför ve spa tek oyunda.",
  "s_soon": "Yakında",
  "s_contact": "Selam ver",
  "s_contact_lead": "Soru, fikir, basın ya da iş birliği: her mesajı okuyoruz.",
  "s_desc": "Usluverse küçük, bağımsız bir oyun stüdyosu. Oyunlarımız: Snip & Spa: Salon Tycoon ve Penguin Rush.",
 },
}

# Per-game page chrome. Snip & Spa's values reproduce its pages exactly as before the second game was added.
SNIP = {"slug": GAME, "short": SHORT, "name": NAME, "logo": "Snip<b>&amp;</b>Spa", "cls": "", "theme": "#1b2a5a"}
PR = {"slug": "penguin-rush/", "short": "Penguin Rush", "name": "Penguin Rush", "logo": "Penguin<b>Rush!</b>",
      "cls": " pr", "theme": "#0f3d6e"}
GAMES = [SNIP, PR]

def page(lang, path, title, body, desc, game=True, g=None):
    t = T[lang]
    g = g or SNIP
    full = (g["slug"] if game else "") + path
    depth = full.count("/") + (1 if lang == "tr" else 0)
    root = "../" * depth
    langroot = root + ("tr/" if lang == "tr" else "")
    other = root + ("" if lang == "tr" else "tr/") + full
    alt_lang = "tr" if lang == "en" else "en"
    if game:
        base = langroot + g["slug"]
        nav = "".join(f'<a href="{base}{h}"{" aria-current=page" if h == path else ""}>{l}</a>' for h, l in t["gnav"])
        foot_links = " · ".join(f'<a href="{base}{h}">{l}</a>' for h, l in t["gnav"][1:])
        full_title = f"{title} · {g['short']}" if path else g["name"]
        brand = f'<a class="brand" href="{base}"><span class="game-logo">{g["logo"]}</span></a>'
        cls = "game" + g["cls"] + (" home" if path == "" else " docpage")
    else:
        nav = "".join(f'<a href="{langroot}{h}"{" aria-current=page" if h == "" else ""}>{l}</a>' for h, l in t["snav"])
        foot_links = " · ".join(f'<a href="{langroot}{x["slug"]}privacy/">{x["short"]}: {t["gnav"][1][1]}</a>' for x in GAMES)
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
<meta name="theme-color" content="{g['theme'] if game else '#050B24'}">
<link rel="alternate" hreflang="{alt_lang}" href="{other}">
<link rel="preload" href="{root}assets/baloo2.woff2" as="font" type="font/woff2" crossorigin>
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
<a class="s-game pr" href="{PR['slug']}">
<div class="s-art"><img src="{root}assets/pr-ios-{lang}-menu.jpg" alt="{P[lang]['alt_menu']}" width="540" height="1173"><img src="{root}assets/pr-ios-{lang}-race2.jpg" alt="{P[lang]['alt_race']}" width="540" height="1173"></div>
<div class="s-copy"><span class="pill">{t['s_soon']}</span><h2><span class="game-logo big">{PR['logo']}</span><small>{P[lang]['sub']}</small></h2><p>{P[lang]['s_desc']}</p><span class="gold-btn">{t['s_game_cta']}</span></div>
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

# ================= Penguin Rush =================
PR_UPDATED = {"en": "December 31, 2026", "tr": "31 Aralık 2026"}

PICON = {
 "sled": '<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 15h15a3 3 0 0 0 3-3"/><path d="M5 15v3M15 15v3M2 18h16"/><circle cx="10" cy="8" r="3"/></g></svg>',
 "snow": '<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7"/><path d="M9 4l3 2 3-2M9 20l3-2 3 2"/></g></svg>',
 "star": ICON["star"],
 "hat": '<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 17h16"/><path d="M6 17c0-6 3-11 7-11 2.5 0 4 2 4 5v6"/><circle cx="13" cy="4" r="1.6"/></g></svg>',
}

WORLDS = {
 "en": [("Rainy City", "Wet streets, warm windows and neon signs at dusk."),
        ("Autumn Farm", "Golden fields and red barns."),
        ("Polar Night", "Purple-blue snow under the northern lights."),
        ("Candy Land", "Pastel cream hills in pink and mint."),
        ("Space Station", "Slide between the stars."),
        ("Ice Temple", "Frozen halls and shining ice."),
        ("Pirate Island", "Sand, waves and treasure chests."),
        ("Sky Islands", "Tracks floating above the clouds."),
        ("Robot City", "Metal towers and blinking lights.")],
 "tr": [("Yağmurlu Şehir", "Alacakaranlıkta ıslak sokaklar, sıcak pencereler, neon tabelalar."),
        ("Sonbahar Çiftliği", "Altın tarlalar ve kırmızı ambarlar."),
        ("Kutup Gecesi", "Kuzey ışıkları altında mor-mavi kar."),
        ("Şeker Diyarı", "Pembe ve nane renginde krema tepeleri."),
        ("Uzay İstasyonu", "Yıldızların arasında kay."),
        ("Buz Tapınağı", "Donmuş salonlar, parlayan buz."),
        ("Korsan Adası", "Kum, dalga ve hazine sandıkları."),
        ("Gökyüzü Adaları", "Bulutların üstünde süzülen pistler."),
        ("Robot Şehri", "Metal kuleler ve yanıp sönen ışıklar.")],
}

P = {
 "en": {
  "sub": "Online sled race",
  "s_desc": "A sled race for 2 to 4 players: quick online matches, private rooms with friends, or offline against bots.",
  "tag": "Grab your sled. Race your friends down the ice.",
  "lead": "Slide downhill with up to four players, jump ramps, collect fish and slow your rivals down with snowballs. Play online, with friends using a room code, or offline against bots.",
  "feat": [
   ("sled", "Up to 4 players", "Quick online match, or make a room and share the code with your friends."),
   ("snow", "Snowballs and surprise boxes", "Throw snowballs, open surprise boxes and race for the golden sled."),
   ("star", "Nine worlds", "From a rainy city to a space station. Nobody is knocked out: a fall lasts just 1.5 seconds."),
   ("hat", "Dress your penguin", "Hats and costumes, just for looks. Nothing you wear makes you faster."),
  ],
  "worlds_h": "Nine worlds to race through",
  "shots_h": "A peek inside",
  "alt_menu": "Penguin Rush main menu with a penguin on its sled",
  "alt_race": "A penguin sliding down an icy city street in the rain",
  "alt_wardrobe": "The Penguin Workshop with colors, costumes and hats",
  "alt_map": "The track map with worlds to unlock",
  "alt_market": "The Fish Market",
  "alt_race3": "A speed boost while collecting fish on a rainy street",
 },
 "tr": {
  "sub": "Online kızak yarışı",
  "s_desc": "2-4 kişilik kızak yarışı: hızlı online eşleşme, arkadaşlarınla özel oda ya da botlara karşı çevrimdışı.",
  "tag": "Kızağını kap, arkadaşlarınla buzda yarış.",
  "lead": "Dört oyuncuya kadar yokuş aşağı kay, rampalardan zıpla, balık topla, kar toplarıyla rakiplerini yavaşlat. Online oyna, oda koduyla arkadaşlarınla yarış ya da internetsiz botlara karşı oyna.",
  "feat": [
   ("sled", "4 oyuncuya kadar", "Hızlı online eşleş ya da oda kur, kodu arkadaşlarınla paylaş."),
   ("snow", "Kar topu ve sürpriz kutular", "Kar topu at, sürpriz kutuları aç, altın kızak için yarış."),
   ("star", "Dokuz dünya", "Yağmurlu şehirden uzay istasyonuna. Kimse elenmez: düşünce yalnız 1,5 saniye beklersin."),
   ("hat", "Penguenini giydir", "Şapkalar ve kostümler yalnız görünüş içindir. Hiçbiri seni hızlandırmaz."),
  ],
  "worlds_h": "Yarışacağın dokuz dünya",
  "shots_h": "İçeriden kareler",
  "alt_menu": "Kızağının üstünde bir penguenle Penguin Rush ana menüsü",
  "alt_race": "Yağmurda buzlu bir şehir caddesinden kayan penguen",
  "alt_wardrobe": "Renk, kostüm ve şapkalarla Penguen Atölyesi",
  "alt_map": "Açılacak dünyalarla pist haritası",
  "alt_market": "Balık Pazarı",
  "alt_race3": "Yağmurlu caddede balık toplarken hız atağı",
 },
}

def pr_shots(root, lang, p):
    """Mağaza görüntüleri: iPhone ve Android, her biri 6 kare (oyunun diline göre)."""
    keys = [("menu", "alt_menu"), ("race2", "alt_race"), ("race3", "alt_race3"), ("wardrobe", "alt_wardrobe"), ("map", "alt_map"), ("market", "alt_market")]
    rows = []
    for plat, label, h in (("ios", "iPhone", 1173), ("android", "Android", 960)):
        imgs = "".join(f'<img src="{root}assets/pr-{plat}-{lang}-{k}.jpg" alt="{p[a]}" width="540" height="{h}" loading="lazy">' for k, a in keys)
        rows.append(f'<h3 class="plat">{label}</h3>\n<div class="shot-grid">{imgs}</div>')
    return "\n".join(rows)


def pr_home(lang):
    t, p = T[lang], P[lang]
    root = "../../" if lang == "tr" else "../"
    feats = "".join(f'<li><span class="ico">{PICON[i]}</span><h3>{a}</h3><p>{b}</p></li>' for i, a, b in p["feat"])
    worlds = "".join(f'<li><span class="num">{n}</span><div><h3>{a}</h3><p>{b}</p></div></li>' for n, (a, b) in enumerate(WORLDS[lang], 1))
    body = f"""<section class="hero"><div class="wrap hero-grid">
<div class="hero-copy">
<h1><span class="game-logo huge">{PR['logo']}</span><span class="sub">{p['sub']}</span></h1>
<p class="tag">{p['tag']}</p>
<p class="lead">{p['lead']}</p>
<p class="gold-btn static">{t['soon']}</p>
</div>
<div class="phone"><img src="{root}assets/pr-ios-{lang}-race2.jpg" alt="{p['alt_race']}" width="540" height="1173"></div>
</div></section>
<div class="floor" aria-hidden="true"></div>
<section class="wrap"><ul class="features">{feats}</ul></section>
<section class="salons"><div class="wrap">
<h2>{p['worlds_h']}</h2>
<ol class="road">{worlds}</ol>
</div></section>
<section class="wrap shots">
<h2>{p['shots_h']}</h2>
{pr_shots(root, lang, p)}
</section>
"""
    return page(lang, "", PR["name"], body, p["tag"], g=PR)

def pr_privacy(lang):
    n = PR["name"]
    del_link = "../delete/"
    if lang == "tr":
        b = f"""<article class="wrap doc">
<h1>Gizlilik Politikası</h1>
<p class="meta">Son güncelleme: {PR_UPDATED['tr']}</p>
<p><strong>Uygulama:</strong> {n}<br><strong>Geliştirici:</strong> {DEV}<br>
<strong>İletişim:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a><br>
<strong>Veri silme talebi (web):</strong> <a href="{del_link}">Veri silme sayfası</a></p>

<h2>Kısaca</h2>
<p>{n} adınızı, e-postanızı, telefon numaranızı, konumunuzu, rehberinizi veya fotoğraflarınızı istemez ve toplamaz. Oyunun kendisi analiz aracı ve bildirim kullanmaz. Zorunlu (geçiş/banner) reklam yoktur; reklam yalnız siz istediğinizde, ödül karşılığında izlenir. Uygulama içi satın alma yalnız balık paketleridir; balık yalnız görünüş alır, oynanışa avantaj sağlamaz. İnternet olmadan da oynayabilirsiniz; bu sırada hiçbir oyun verisi cihazınızdan gönderilmez.</p>

<h2>Cihazınızda saklanan veriler</h2>
<ul>
<li><strong>Oyun ilerlemesi:</strong> balık, seviye, kıyafetler, kupalar, rekorlar ve görevler cihazınızda saklanır; internet varken anonim oyuncu kimliğinize bağlı olarak Unity'nin sunucularında da tutulur (bkz. Bulut kaydı ve sıralama).</li>
<li><strong>Ayarlar:</strong> ses, kontrol yöntemi, grafik ve titreşim tercihleri ile reklam tercihiniz yalnızca cihazınızda saklanır.</li>
</ul>

<h2>Online oynadığınızda</h2>
<p>ONLINE YARIŞ veya ARKADAŞLARLA ile online yarıştığınızda oyun Unity Gaming Services hizmetlerini kullanır:</p>
<ul>
<li><strong>Anonim oyuncu kimliği:</strong> Unity <strong>Authentication</strong> size otomatik olarak anonim bir oyuncu kimliği verir. Sizden giriş, e-posta veya şifre istenmez. Oda kurmak, eşleşmek, bulut kaydı ve sıralama aynı kimliği kullanır.</li>
<li><strong>Google Play Games / Game Center:</strong> Cihazınızda Google Play Games'e (Android) ya da Game Center'a (iOS) giriş yaptıysanız oyun, anonim oyuncu kimliğinizi bu hesabın oyuncu kimliğine kendiliğinden bağlar. Böylece oyunu silip yeniden yüklediğinizde ilerlemeniz geri gelir. Oyun bunun için ayrı bir giriş ekranı açmaz; Google ya da Apple'dan adınızı, e-postanızı veya arkadaş listenizi almaz, yalnızca platformun verdiği oyuncu kimliğini Unity Authentication'da saklar.</li>
<li><strong>Oda ve eşleşme:</strong> Unity <strong>Multiplayer Services</strong> oyuncuları aynı odada buluşturur. Oda bilgileri (oda kodu, oyuncu sayısı, oyun sürümü) yarış süresince tutulur ve oda kapanınca silinir.</li>
<li><strong>Bağlantı:</strong> Telefonlar Unity <strong>Relay</strong> sunucuları üzerinden birbirine bağlanır. Diğer oyuncular IP adresinizi görmez. Yarış, odayı kuran oyuncunun telefonunda yürür; yarış sırasında penguenlerin konumu, hareketleri ve eşyaları gibi oyun bilgileri oyuncular arasında aktarılır.</li>
<li><strong>Oyuncu adı:</strong> Seçtiğiniz oyuncu adı (3–12 karakter) yarıştaki diğer oyunculara lobide ve sonuç tablosunda gösterilir. Ad cihazınızda saklanır; bulut kaydınızın parçası olarak sunucuda da tutulur ve sezon sıralamasında diğer oyunculara görünür. Uygunsuz kelimeler süzülür. Gerçek adınızı kullanmamanızı öneririz.</li>
<li><strong>Oyuncu adı bildirme ve gizleme:</strong> Uygunsuz bir ad görürseniz AYARLAR &gt; BİLGİ &gt; OYUNCU BİLDİR'den bize e-postayla bildirebilir ya da o adı kendi cihazınızda gizleyebilirsiniz (gizlenen ad her yerde "Penguen" görünür). Son gördüğünüz adların listesi ve gizlediğiniz adlar yalnız cihazınızda tutulur. Bildirimleri inceler, uygunsuz adı kaldırırız.</li>
<li>Unity bu hizmetleri çalıştırırken IP adresinizden kaba konum (en yakın sunucuyu seçmek için) ve tanı bilgisi işleyebilir.</li>
</ul>
<p>Oyunda sohbet, sesli konuşma veya oyuncular arası mesajlaşma yoktur.</p>

<h2>Bulut kaydı ve sıralama</h2>
<p>Oyun ilerlemeniz, anonim oyuncu kimliğinize bağlı olarak Unity <strong>Cloud Code</strong> hizmetiyle ("PenguenProgress" modülü) Unity'nin sunucularında saklanır:</p>
<ul>
<li><strong>Saklanan veri:</strong> oyun ilerlemeniz (balık, seviye/XP, sahip olunan kıyafetler, kupa ve lig bilgisi, sezon puanı, görevler, rekorlar, başarımlar) ve seçtiğiniz oyuncu adı. Bunlar bir kayıt formu değildir; ad, e-posta veya telefon numarası içermez.</li>
<li><strong>Yarış raporları:</strong> herkese açık bir yarış bitince her oyuncunun oyunu bitiş sırasını (oyuncu numaraları ve süreler) sunucuya bildirir; sezon puanı, oyuncuların çoğu aynı sırayı bildirdiğinde verilir. Bu raporlar ad içermez, yalnız rastgele oyuncu numaraları içerir.</li>
<li><strong>Sıralama:</strong> sezon sıralamasında en iyi 10 oyuncunun adı ve puanı ile kendi sıranız gösterilir. Diğer oyuncular sizinle ilgili yalnızca bu adı ve puanı görür.</li>
<li><strong>Nasıl çalışır:</strong> her yarış ve ödül, ilerlemeyi değiştiren bir komut üretir; komutlar internet varken sunucuya gönderilir. İnternet yoksa cihazınızda bekler, bağlantı gelince gönderilir.</li>
<li><strong>Saklama süresi:</strong> bulut kaydı ve anonim oyuncu kimliği, verilerinizi silene kadar saklanır (bkz. Verilerin saklanması ve silinmesi).</li>
</ul>

<h2>Reklamlar</h2>
<p>Oyunda zorunlu reklam yoktur. Yalnızca ödüllü reklam vardır ve yalnız siz istediğinizde gösterilir: yarış sonunda 2 KATINA ÇIKAR'a dokunarak son yarışın balığını ikiye katlayabilirsiniz (günde en çok 5 kez); günlük giriş ödülünü bir reklamla ikiye katlayabilirsiniz (günde 1 kez); Balık Pazarı'ndaki balık paketleri penceresinde reklam izleyip ücretsiz 30 balık alabilirsiniz (günde en çok 3 kez). Reklam izlemedikçe reklam yazılımı hiç başlatılmaz. Uygunsuz ya da yaşa uygun olmayan bir reklam görürseniz AYARLAR &gt; BİLGİ &gt; REKLAM BİLDİR'den bize yazabilirsiniz.</p>
<ul>
<li><strong>Reklam ağı:</strong> reklamlar Unity <strong>LevelPlay</strong> reklam aracılık hizmeti üzerinden <strong>Unity Ads</strong> ağından gelir.</li>
<li><strong>Reklam tercihi:</strong> ilk reklamdan önce bir kez sorulur: reklamlar ilgi alanınıza göre (kişiselleştirilmiş) mi, genel mi gösterilsin. İki seçenek de aynı ödülü verir. Kararınızı daha sonra AYARLAR &gt; BİLGİ ekranından değiştirebilirsiniz. <strong>iOS'ta</strong> bu soru sorulmaz: reklamlar her zaman genel gösterilir, ilgi alanına göre seçilmez.</li>
<li><strong>Reklam ağının işleyebileceği veriler:</strong> reklam tanımlayıcısı (Android'de Advertising ID; iOS'ta oyun izin istemez, IDFA kullanılmaz), cihaz ve uygulama bilgileri (cihaz modeli, işletim sistemi ve uygulama sürümü), IP adresi ve reklam etkileşimleri. Genel reklamı seçerseniz bu veriler ilgi profilinizi oluşturmak için kullanılmaz.</li>
<li>Haklarınız ve ayrıntılar: <a href="https://unity.com/legal/privacy-policy">https://unity.com/legal/privacy-policy</a></li>
</ul>

<h2>Uygulama içi satın alma</h2>
<p>Balık Pazarı'nda gerçek parayla balık paketi satın alabilirsiniz. Ödeme, cihazınızın uygulama mağazası üzerinden yapılır (Android'de Google Play Faturalandırma, iOS'ta App Store); kart veya ödeme bilgisi bize gelmez, biz görmez ve saklamayız. Satın alma kaydı (alınan ürün, işlem kimliği) mağazada ve Unity'nin satın alma hizmetinde tutulur; mağazanın kuralları geçerlidir. Balık yalnız görünüş (şapka, kostüm) alır; oynanışa avantaj sağlamaz.</p>

<h2>Unity</h2>
<p>Kimlik doğrulama, bulut kaydı, sıralama, çok oyunculu hizmetler, reklam ve satın alma Unity Technologies tarafından sağlanır ve Unity gizlilik politikasına tabidir. Unity oyun motoru ayrıca cihaz modeli ve işletim sistemi sürümü gibi anonim donanım istatistikleri toplayabilir. Ayrıntılar: <a href="https://unity.com/legal/privacy-policy">https://unity.com/legal/privacy-policy</a></p>
<p><strong>Veri paylaştığımız üçüncü taraflar:</strong> verilerinizi yalnız bu politikada anlatılan hizmetleri sağlamak için ve yalnız bu politikadakiyle aynı ya da eşdeğer koruma sağlayan hizmet sağlayıcılarla paylaşırız: Unity Technologies (kendi gizlilik politikası ve veri işleme şartlarıyla), ödeme ve platform hesabı için Google ve Apple (kendi kurallarıyla). Verilerinizi satmayız; başka kimseyle paylaşmayız.</p>

<h2>ABD'de oturan kullanıcılar (CCPA)</h2>
<p>Kişisel verilerinizi satmıyoruz. Reklam tercihinizde genel reklamı seçtiyseniz oyun, reklam SDK'sına ABD için "verilerimi satma / paylaşma" sinyalini gönderir. Kişiselleştirilmiş reklam seçmek yalnızca reklamların ilgi alanınıza göre gösterilmesine izin verir; bu bir veri satışı değildir.</p>

<h2>Verilerin saklanması ve silinmesi</h2>
<ul>
<li><strong>Oyunun içinden:</strong> AYARLAR &gt; BİLGİ &gt; VERİLERİMİ SİL. Bu cihazdaki ilerlemeniz ve ayarlarınız silinir. Daha önce online oynadıysanız anonim oyuncu kimliğiniz, kimliğe bağlı bulut ilerlemeniz, sıralamadaki yeriniz, gönderdiğiniz yarış raporları ve Google Play Games / Game Center bağlantısı da Unity'den kalıcı olarak silinir. Önce sunucudaki veriler silinir; sunucu silemezse (ör. internet yoksa) oyun hiçbir şeyi silmeden sizi uyarır.</li>
<li><strong>Uygulamayı kaldırarak:</strong> cihazdaki kayıt ve reklam tercihiniz silinir. Sunucudaki kimlik ve bulut kaydı kaldırmayla gitmez. Kaydınız Google Play Games ya da Game Center hesabınıza bağlıysa oyunu yeniden yükleyip aynı hesapla açınca kaydınız geri gelir ve yukarıdaki adımla silebilirsiniz. Ayrıntılar ve talep için <a href="{del_link}">veri silme sayfası</a>. Talepleri {DAYS['tr']} içinde yanıtlarız.</li>
<li>Oda bilgileri oda kapanınca silinir. Bulut kaydı ve anonim oyuncu kimliği siz silene kadar Unity'de saklanır.</li>
</ul>

<h2>Çocuklar</h2>
<p>Oyun 13 yaş ve üzeri genel kitleye yöneliktir. 13 yaşın altındaki çocuklardan bilerek kişisel veri toplamayız; oyun, reklam ağlarına "çocuk değil" (13+) bildirimi yapar. Bir ebeveyn veya vasi olarak endişeniz varsa yukarıdaki adrese yazabilirsiniz.</p>

<h2>Değişiklikler</h2>
<p>Oyuna yeni bir özellik eklenirse ya da bir hizmet değişirse bu politika güncellenir ve yeni tarih yukarıya yazılır.</p>
</article>"""
        return page("tr", "privacy/", "Gizlilik Politikası", b, f"{n} gizlilik politikası", g=PR)
    b = f"""<article class="wrap doc">
<h1>Privacy Policy</h1>
<p class="meta">Last updated: {PR_UPDATED['en']}</p>
<p><strong>App:</strong> {n}<br><strong>Developer:</strong> {DEV}<br>
<strong>Contact:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a><br>
<strong>Data deletion requests (web):</strong> <a href="{del_link}">Data deletion page</a></p>

<h2>In short</h2>
<p>{n} does not ask for or collect your name, email address, phone number, location, contacts or photos. The game itself uses no analytics tools and sends no notifications. There are no forced (interstitial or banner) ads; ads are shown only when you ask for one, in exchange for a reward. In-app purchases are fish packs only; fish buys nothing but looks and gives no gameplay advantage. You can play without internet; while you are offline, no game data leaves your device.</p>

<h2>Data stored on your device</h2>
<ul>
<li><strong>Game progress:</strong> fish, level, outfits, trophies, records and quests are stored on your device; when internet is available they are also kept on Unity's servers under your anonymous player ID (see Cloud save and leaderboards).</li>
<li><strong>Settings:</strong> sound, control method, graphics and vibration preferences, and your ad preference are stored only on your device.</li>
</ul>

<h2>When you play online</h2>
<p>When you race online with ONLINE RACE or WITH FRIENDS, the game uses Unity Gaming Services:</p>
<ul>
<li><strong>Anonymous player ID:</strong> Unity <strong>Authentication</strong> automatically gives you an anonymous player ID. You are not asked to sign in or for an email or password. Rooms, matchmaking, cloud save and leaderboards all use the same ID.</li>
<li><strong>Google Play Games / Game Center:</strong> If you are signed in to Google Play Games (Android) or Game Center (iOS) on your device, the game automatically links your anonymous player ID to that account's player ID. This way your progress comes back if you delete and reinstall the game. The game does not open a separate sign-in screen for this; it does not get your name, email or friends list from Google or Apple, and stores only the player ID the platform provides, in Unity Authentication.</li>
<li><strong>Rooms and matchmaking:</strong> Unity <strong>Multiplayer Services</strong> brings players together in the same room. Room information (room code, number of players, game version) is kept while the race lasts and deleted when the room closes.</li>
<li><strong>Connection:</strong> Phones connect to each other through Unity <strong>Relay</strong> servers. Other players do not see your IP address. The race runs on the phone of the player who created the room; during the race, game information such as the penguins' positions, movements and items is exchanged between players.</li>
<li><strong>Player name:</strong> The player name you choose (3–12 characters) is shown to the other players in the race, in the lobby and on the results table. The name is stored on your device; as part of your cloud save it is also kept on the server and shown to other players on the season leaderboard. Inappropriate words are filtered. We recommend not using your real name.</li>
<li><strong>Reporting and hiding player names:</strong> If you see an inappropriate name, you can report it to us by email or hide it on your own device under SETTINGS &gt; INFO &gt; REPORT PLAYER (a hidden name shows as "Penguin" everywhere). The list of names you saw recently and the names you hid are kept only on your device. We review reports and remove inappropriate names.</li>
<li>While running these services, Unity may process coarse location derived from your IP address (to pick the nearest server) and diagnostic information.</li>
</ul>
<p>The game has no chat, voice chat or messaging between players.</p>

<h2>Cloud save and leaderboards</h2>
<p>Your game progress is stored on Unity's servers under your anonymous player ID, using Unity <strong>Cloud Code</strong> (the "PenguenProgress" module):</p>
<ul>
<li><strong>Data stored:</strong> your game progress (fish, level/XP, owned outfits, trophy and league information, season points, quests, records, achievements) and the player name you chose. This is not a sign-up form; it contains no name, email or phone number.</li>
<li><strong>Race reports:</strong> when a public race ends, each player's game reports the finishing order (player numbers and times) to the server; season points are awarded when most players report the same order. These reports contain no names, only random player numbers.</li>
<li><strong>Leaderboard:</strong> the season leaderboard shows the names and points of the top 10 players, plus your own rank. Other players see only this name and this score about you.</li>
<li><strong>How it works:</strong> every race and reward produces a command that changes your progress; commands are sent to the server while you are online. Without internet they wait on your device and are sent when the connection returns.</li>
<li><strong>Retention:</strong> the cloud save and the anonymous player ID are kept until you delete your data (see Data retention and deletion).</li>
</ul>

<h2>Ads</h2>
<p>There are no forced ads in the game. There are only rewarded ads, shown only when you ask for one: after a race you can double that race's fish (at most 5 times a day); you can double your daily login reward with one ad (once a day); and in the fish packs window of the Fish Market you can watch an ad for 30 free fish (at most 3 times a day). Until you tap the ad button, the ad software is never started. If you see an inappropriate or age-inappropriate ad, you can write to us under SETTINGS &gt; INFO &gt; REPORT AD.</p>
<ul>
<li><strong>Ad network:</strong> ads come from the <strong>Unity Ads</strong> network through the Unity <strong>LevelPlay</strong> ad mediation service.</li>
<li><strong>Ad preference:</strong> before your first ad you are asked once whether ads should be chosen by your interests (personalized) or general. Both choices give the same reward. You can change your choice later in the SETTINGS (AYARLAR) &gt; INFO (BİLGİ) screen. <strong>On iOS</strong> you are not asked: ads are always general and never chosen by your interests.</li>
<li><strong>Data the ad network may process:</strong> your advertising identifier (Advertising ID on Android; on iOS the game does not ask for permission and IDFA is not used), device and app information (device model, operating system and app version), IP address, and ad interactions. If you choose general ads, this data is not used to build an interest profile about you.</li>
<li>Your rights and details: <a href="https://unity.com/legal/privacy-policy">https://unity.com/legal/privacy-policy</a></li>
</ul>

<h2>In-app purchases</h2>
<p>In the Fish Market you can buy fish packs with real money. Payment is handled by your device's app store (Google Play Billing on Android, the App Store on iOS); your card or payment details never reach us — we do not see or store them. Purchase records (the product bought, the transaction ID) are kept by the store and Unity's purchasing service, under the store's own rules. Fish buys nothing but looks (hats, costumes); it gives no gameplay advantage.</p>

<h2>Unity</h2>
<p>Authentication, cloud save, leaderboards, multiplayer services, ads and purchases are provided by Unity Technologies and governed by Unity's privacy policy. The Unity engine may also collect anonymous hardware statistics such as device model and operating system version. Details: <a href="https://unity.com/legal/privacy-policy">https://unity.com/legal/privacy-policy</a></p>
<p><strong>Third parties we share data with:</strong> we share your data only to provide the services described in this policy, and only with service providers that give the same or equal protection as this policy: Unity Technologies (under its own privacy policy and data processing terms), and Google and Apple for payments and platform accounts (under their own rules). We do not sell your data and do not share it with anyone else.</p>

<h2>Users in the United States (CCPA)</h2>
<p>We do not sell your personal data. If you choose general ads in the ad preference, the game sends a "do not sell / do not share" signal to the ad SDK for the United States. Choosing personalized ads only allows ads to be shown based on your interests; it is not a sale of data.</p>

<h2>Data retention and deletion</h2>
<ul>
<li><strong>In the game:</strong> SETTINGS (AYARLAR) &gt; INFO (BİLGİ) &gt; DELETE MY DATA (VERİLERİMİ SİL). This deletes your progress and settings on this device. If you have played online, your anonymous player ID, the cloud save linked to it, your place on the leaderboard, the race reports you sent and the Google Play Games / Game Center link are also permanently deleted from Unity. The server data is deleted first; if the server cannot delete it (for example without internet), the game warns you and deletes nothing.</li>
<li><strong>By uninstalling the app:</strong> the save and your ad preference on your device are deleted. The ID and cloud save on the server do not go away with uninstalling. If your save is linked to your Google Play Games or Game Center account, reinstalling the game and opening it with the same account brings your save back, and you can then delete it with the steps above. For details and requests, see the <a href="{del_link}">data deletion page</a>. We respond to requests within {DAYS['en']}.</li>
<li>Room information is deleted when the room closes. The cloud save and the anonymous player ID are kept at Unity until you delete them.</li>
</ul>

<h2>Children</h2>
<p>The game is intended for a general audience aged 13 and over. We do not knowingly collect personal data from children under 13; the game tells the ad networks that the player is not a child (13+). If you are a parent or guardian with concerns, you can write to the address above.</p>

<h2>Changes</h2>
<p>If a new feature is added to the game or a service changes, this policy is updated and the new date is shown at the top.</p>
<p class="meta">This English version is a translation of the Turkish policy.</p>
</article>"""
    return page("en", "privacy/", "Privacy Policy", b, f"{n} privacy policy", g=PR)

def pr_support(lang):
    n = PR["name"]
    if lang == "tr":
        b = f"""<article class="wrap doc">
<h1>Destek</h1>
<p>Bir sorun mu yaşıyorsun, ya da bir önerin mi var? Bize <a href="mailto:{EMAIL}?subject=Penguin%20Rush%20destek">{EMAIL}</a> adresinden yaz. Cihaz modelini, işletim sistemi sürümünü, oyunun sürüm numarasını (AYARLAR &gt; BİLGİ &gt; KÜNYE ekranında) ve sorunu kısaca yazman işimizi hızlandırır.</p>
<h2>Sık sorulan sorular</h2>
<h3>Arkadaşımla aynı yarışa nasıl girerim?</h3>
<p>ARKADAŞLARLA'ya dokun, oda kur ve ekrandaki kodu arkadaşına gönder. Arkadaşın aynı ekrandan kodu girerek odana katılır. İkiniz de oyunun aynı sürümünü kullanmalısınız; biri eski sürümdeyse oyunu güncelleyin.</p>
<h3>"Bağlantı kurulamadı" diyor.</h3>
<p>İnternet bağlantını kontrol et ve tekrar dene. Mobil veri ya da başka bir Wi-Fi ağı denemek de işe yarayabilir. Sorun sürerse cihaz modeliyle birlikte bize yaz.</p>
<h3>Online rakip bulamıyorum.</h3>
<p>ONLINE YARIŞ birkaç saniye rakip arar. Kimse yoksa lobide bot ekleyip hemen başlayabilir ya da ÇEVRİMDIŞI modda (HIZLI YARIŞ) botlara karşı oynayabilirsin.</p>
<h3>Telefonumu değiştirdim, ilerlemem ne olacak?</h3>
<p>İlerlemen cihazında saklanır; internet varken Unity sunucusunda da yedeklenir. Telefonunda Google Play Games'e (Android) ya da Game Center'a (iOS) girdiysen kaydın bu hesaba kendiliğinden bağlanır: yeni telefonda ya da oyunu silip yeniden yükleyince aynı hesapla oyunu açman yeterli, internet varken kaydın geri gelir. Android'den iPhone'a ya da iPhone'dan Android'e taşıma yok. Sorun olursa <a href="mailto:{EMAIL}?subject=Penguin%20Rush%20destek">{EMAIL}</a> adresinden bize yaz.</p>
<h3>Satın alma ya da reklam var mı?</h3>
<p>Zorunlu reklam yok. Yarış sonunda istersen ödüllü reklam izleyip o yarışın balığını ikiye katlayabilirsin (günde en çok 5 kez). Günlük giriş ödülünü de bir reklamla ikiye katlayabilirsin (günde 1 kez) ve balık paketleri penceresinde reklam izleyip ücretsiz 30 balık alabilirsin (günde en çok 3 kez). Balık Pazarı'nda gerçek parayla balık paketi alınabilir. Şapka, kostüm ve görünüşler yalnız görünüşü değiştirir; hiçbir satın alma oyunda avantaj sağlamaz. Android'de reklam tercihini (ilgi alanına göre / genel) AYARLAR &gt; BİLGİ'den değiştirebilirsin; iOS'ta reklamlar hep genel.</p>
<h3>Verilerimi nasıl silerim?</h3>
<p>Oyunda AYARLAR &gt; BİLGİ &gt; VERİLERİMİ SİL. Ayrıntılar için <a href="../delete/">veri silme sayfasına</a> bak.</p>
<h3>Uygunsuz bir oyuncu adı ya da reklam gördüm.</h3>
<p>AYARLAR &gt; BİLGİ &gt; OYUNCU BİLDİR'de son gördüğün adlar listelenir: BİLDİR ile bize e-posta gönderebilir, GİZLE ile o adı kendi telefonunda "Penguen" olarak gösterebilirsin. Uygunsuz bir reklam için aynı ekrandaki REKLAM BİLDİR'e dokun ya da <a href="mailto:{EMAIL}?subject=Penguin%20Rush%20destek">{EMAIL}</a> adresine yaz. Bildirimleri en kısa sürede inceleriz.</p>
<h3>Oyunun dilini nasıl değiştiririm?</h3>
<p>Oyun telefonunun diline göre Türkçe ya da İngilizce açılır. AYARLAR ekranındaki dil düğmesiyle değiştirebilirsin.</p>
<p class="meta">Gizlilikle ilgili ayrıntılar için <a href="../privacy/">gizlilik politikası</a>.</p>
</article>"""
        return page("tr", "support/", "Destek", b, f"{n} destek ve sık sorulan sorular", g=PR)
    b = f"""<article class="wrap doc">
<h1>Support</h1>
<p>Having a problem, or have an idea? Write to us at <a href="mailto:{EMAIL}?subject=Penguin%20Rush%20support">{EMAIL}</a>. Including your device model, OS version, the game's version number (on the SETTINGS &gt; INFO &gt; CREDITS screen) and a short description of the problem helps us answer faster.</p>
<p class="meta">The game is in English and Turkish: it follows your phone's language, and you can switch it in SETTINGS. Turkish menu names are given in brackets.</p>
<h2>Frequently asked questions</h2>
<h3>How do I join the same race as my friend?</h3>
<p>Tap WITH FRIENDS (ARKADAŞLARLA), create a room and send the code on screen to your friend. Your friend enters the code on the same screen to join your room. You both need the same version of the game; if one of you has an older version, update the game.</p>
<h3>It says "Couldn't connect" (Bağlantı kurulamadı).</h3>
<p>Check your internet connection and try again. Trying mobile data or another Wi-Fi network can also help. If the problem continues, write to us with your device model.</p>
<h3>I can't find online opponents.</h3>
<p>ONLINE RACE (ONLINE YARIŞ) searches for opponents for a few seconds. If nobody is around, you can add bots in the lobby and start right away, or play against bots in OFFLINE (ÇEVRİMDIŞI) mode with QUICK RACE.</p>
<h3>I changed my phone. What happens to my progress?</h3>
<p>Your progress is stored on your device; when there is an internet connection, it is also backed up on Unity's server. If you are signed in to Google Play Games (Android) or Game Center (iOS) on your phone, your save is linked to that account automatically: on a new phone, or after deleting and reinstalling the game, just open the game with the same account and your save comes back while you are online. Moving between Android and iPhone is not possible. If you run into a problem, write to us at <a href="mailto:{EMAIL}?subject=Penguin%20Rush%20support">{EMAIL}</a>.</p>
<h3>Are there purchases or ads?</h3>
<p>There are no forced ads. After a race, you can choose to watch a rewarded ad to double the fish from that race (at most 5 times a day). You can also double your daily login reward with one ad (once a day) and get 30 free fish for an ad in the fish packs window (at most 3 times a day). In the FISH MARKET (BALIK PAZARI) you can buy fish packs with real money. Hats, costumes and looks only change your appearance; no purchase gives an in-game advantage. On Android you can change your ad preference (interest-based / general) under SETTINGS (AYARLAR) &gt; INFO (BİLGİ); on iOS ads are always general.</p>
<h3>How do I delete my data?</h3>
<p>In the game: SETTINGS (AYARLAR) &gt; INFO (BİLGİ) &gt; DELETE MY DATA (VERİLERİMİ SİL). See the <a href="../delete/">data deletion page</a> for details.</p>
<h3>I saw an inappropriate player name or ad.</h3>
<p>SETTINGS &gt; INFO &gt; REPORT PLAYER lists the names you saw recently: REPORT sends us an email, HIDE shows that name as "Penguin" on your own phone. For an inappropriate ad, tap REPORT AD on the same screen or write to <a href="mailto:{EMAIL}?subject=Penguin%20Rush%20support">{EMAIL}</a>. We review reports as soon as possible.</p>
<h3>How do I change the game's language?</h3>
<p>The game opens in English or Turkish depending on your phone's language. You can switch it with the language button on the SETTINGS screen.</p>
<p class="meta">For privacy details, see the <a href="../privacy/">privacy policy</a>.</p>
</article>"""
    return page("en", "support/", "Support", b, f"{n} support and FAQ", g=PR)

def pr_delete(lang):
    n = PR["name"]
    if lang == "tr":
        mail = f"mailto:{EMAIL}?subject=Penguin%20Rush%20veri%20silme%20talebi"
        b = f"""<article class="wrap doc">
<h1>Veri silme</h1>
<p>Bu sayfa, {DEV} tarafından geliştirilen <strong>{n}</strong> oyunundaki verilerini nasıl silebileceğini anlatır.</p>
<h2>1. Oyunun içinden (en hızlı yol)</h2>
<ol>
<li>Oyunu aç, ana menüde <strong>AYARLAR</strong>'a dokun.</li>
<li>Alttaki <strong>BİLGİ</strong> düğmesine dokun.</li>
<li><strong>VERİLERİMİ SİL</strong>'e dokun, <strong>DEVAM ET</strong> ve <strong>EVET, HEPSİNİ SİL</strong> ile onayla.</li>
</ol>
<p>Bu cihazdaki tüm ilerlemen (balık, seviye, kıyafetler, kupalar, rekorlar) ve ayarların (reklam tercihin dahil) hemen silinir. Daha önce online oynadıysan oyuncu kimliğin, kimliğe bağlı bulut ilerlemen, sıralamadaki yerin, gönderdiğin yarış raporları ve Google Play Games / Game Center bağlantısı da Unity'den kalıcı olarak silinir. Önce sunucudaki veriler silinir. Bunun için internet gerekir; sunucu silemezse oyun hiçbir şeyi silmeden bunu söyler, bağlanıp tekrar denersin.</p>
<h2>2. Oyunu kaldırdıysan</h2>
<p>Cihazdaki kayıt, uygulamayı kaldırınca silinir. Sunucudaki kayıt ise kaldırmayla gitmez; ne olacağı kaydının bir platform hesabına bağlı olup olmadığına göre değişir:</p>
<h3>Kaydın Google Play Games ya da Game Center hesabına bağlıysa</h3>
<p>Oynarken telefonunda Google Play Games'e (Android) ya da Game Center'a (iOS) girmiş durumdaysan oyun kaydını bu hesaba kendiliğinden bağlamıştır. Oyunu yeniden yükle, aynı hesap telefonda açıkken ve internet varken oyunu aç: kaydın geri gelir. Sonra yukarıdaki adımlarla (AYARLAR &gt; BİLGİ &gt; VERİLERİMİ SİL) her şeyi silebilirsin. Silindikten sonra oyunu tekrar açarsan yepyeni, boş bir kayıt başlar.</p>
<h3>Kaydın bir platform hesabına bağlı değilse</h3>
<p>Platform hesabı olmadan oluşan oyuncu kimliği adına, e-postana veya telefonuna bağlı değildir ve oyunda bir hesap adı yoktur. Bu yüzden hangi kimliğin sana ait olduğunu bulamayız ve bunu senin adına silemeyiz. Bu kimlik yalnızca rastgele bir oyuncu numarasıdır; kişisel bilgi içermez. Oyunu kaldırınca bu kimliği açan anahtar da cihazdan silinir, eski kimlik bir daha kullanılmaz. Kimliğin de silinsin istiyorsan, oyunu kaldırmadan önce yukarıdaki adımları izle.</p>
<p>Sorun ya da talebin için <a href="{mail}">{EMAIL}</a> adresine yazabilirsin. Talepleri {DAYS['tr']} içinde yanıtlarız.</p>
<h2>Silinen veriler</h2>
<ul>
<li>Cihazdaki oyun ilerlemen ve ayarların (reklam tercihin dahil),</li>
<li>Unity Authentication'daki oyuncu kimliğin ve varsa Google Play Games / Game Center bağlantısı (online oynadıysan),</li>
<li>Bu kimliğe bağlı bulut ilerlemen (balık, kıyafetler, kupalar, sezon puanı, oyuncu adın), sıralamadaki yerin ve gönderdiğin yarış raporları.</li>
</ul>
<h2>Zaten saklanmayan veriler</h2>
<ul>
<li>Oda bilgileri (oda kodu, oyuncu sayısı) oda kapanınca kendiliğinden silinir.</li>
</ul>
<h2>Silinmeyen ya da bizim silemeyeceğimiz veriler</h2>
<ul>
<li><strong>Cihazdaki kayıt:</strong> uygulamayı kaldırınca ya da verilerini temizleyince silinir.</li>
<li><strong>Satın alma kayıtları:</strong> Google Play ve Apple, alımları kendi kurallarıyla tutar; ödeme bilgisi bize hiç gelmez. Sunucumuz da her alımın işlem anahtarını ve hangi oyuncu numarasında kullanıldığını saklar; böylece aynı makbuz ikinci kez kullanılamaz. Bu kayıt ad, e-posta veya ödeme bilgisi içermez ve silme sonrasında artık kimseye bağlanmayan bir numarayı gösterir.</li>
<li><strong>Diğer oyuncuların yarış raporları:</strong> seninle aynı yarışta olan oyuncuların gönderdiği bitiş sırasında senin rastgele oyuncu numaran geçebilir. Bu raporlar onlara aittir ve ad içermez.</li>
<li><strong>Google Play Games ve Game Center hesabın:</strong> Google'a ve Apple'a aittir. Oyun yalnızca bu hesapla bağlantısını siler; hesabın kendisi ve oradaki oyun geçmişi Google'ın ya da Apple'ın ayarlarından yönetilir.</li>
<li><strong>Reklam verileri:</strong> reklam ağlarındadır; cihazının reklam ayarlarını ve <a href="https://unity.com/legal/privacy-policy">Unity gizlilik politikasındaki</a> talep seçeneklerini kullan.</li>
</ul>
<p class="meta">Ayrıntılar: <a href="../privacy/">gizlilik politikası</a>.</p>
</article>"""
        return page("tr", "delete/", "Veri silme", b, f"{n} veri silme", g=PR)
    mail = f"mailto:{EMAIL}?subject=Penguin%20Rush%20data%20deletion%20request"
    b = f"""<article class="wrap doc">
<h1>Data deletion</h1>
<p>This page explains how to delete your data in <strong>{n}</strong>, developed by {DEV}.</p>
<p class="meta">The game is in English and Turkish: it follows your phone's language, and you can switch it in SETTINGS. Turkish menu names are given in brackets.</p>
<h2>1. In the game (fastest)</h2>
<ol>
<li>Open the game and tap <strong>SETTINGS</strong> (AYARLAR) on the main menu.</li>
<li>Tap the <strong>INFO</strong> (BİLGİ) button at the bottom.</li>
<li>Tap <strong>DELETE MY DATA</strong> (VERİLERİMİ SİL), then confirm with <strong>CONTINUE</strong> (DEVAM ET) and <strong>YES, DELETE EVERYTHING</strong> (EVET, HEPSİNİ SİL).</li>
</ol>
<p>All your progress on this device (fish, level, outfits, trophies, records) and your settings (including your ad preference) are deleted right away. If you have played online, your player ID, the cloud save linked to it, your place on the leaderboard, the race reports you sent and the Google Play Games / Game Center link are also permanently deleted from Unity. The server data is deleted first. This needs an internet connection; if the server cannot delete it, the game tells you so without deleting anything, and you can connect and try again.</p>
<h2>2. If you have uninstalled the game</h2>
<p>The save on your device is deleted when you uninstall the app. The save on the server does not go away with uninstalling; what happens depends on whether your save is linked to a platform account:</p>
<h3>If your save is linked to Google Play Games or Game Center</h3>
<p>If you were signed in to Google Play Games (Android) or Game Center (iOS) on your phone while playing, the game has linked your save to that account automatically. Reinstall the game and open it while the same account is signed in on the phone and you are online: your save comes back. Then you can delete everything with the steps above (SETTINGS &gt; INFO &gt; DELETE MY DATA). If you open the game again after deleting, a brand-new, empty save starts.</p>
<h3>If your save is not linked to a platform account</h3>
<p>A player ID created without a platform account is not linked to your name, email or phone, and the game has no account name. This means we cannot tell which ID is yours and cannot delete it on your behalf. The ID is only a random player number and contains no personal information. When you uninstall the game, the key that opens this ID is removed from the device too, and the old ID is never used again. If you want the ID deleted as well, follow the steps above before uninstalling.</p>
<p>For questions or requests, write to <a href="{mail}">{EMAIL}</a>. We respond within {DAYS['en']}.</p>
<h2>Data that is deleted</h2>
<ul>
<li>Your game progress and settings on the device (including your ad preference),</li>
<li>Your player ID in Unity Authentication and, if there is one, its Google Play Games / Game Center link (if you played online),</li>
<li>The cloud save linked to this ID (fish, outfits, trophies, season points, player name), your place on the leaderboard and the race reports you sent.</li>
</ul>
<h2>Data that is not kept in the first place</h2>
<ul>
<li>Room information (room code, number of players) is deleted automatically when the room closes.</li>
</ul>
<h2>Data that is not deleted, or that we cannot delete</h2>
<ul>
<li><strong>The save on your device:</strong> deleted when you uninstall the app or clear its data.</li>
<li><strong>Purchase records:</strong> kept by Google Play and Apple under their own rules; your payment details never reach us. Our server also keeps each purchase's transaction key and the player number it was used on, so the same receipt cannot be used twice. This record contains no name, email or payment details, and after deletion it points to a number no longer linked to anyone.</li>
<li><strong>Other players' race reports:</strong> the finishing order sent by players who raced with you may include your random player number. These reports belong to them and contain no names.</li>
<li><strong>Your Google Play Games and Game Center account:</strong> belongs to Google and Apple. The game deletes only its link to that account; the account itself and the game history there are managed in Google's or Apple's settings.</li>
<li><strong>Advertising data:</strong> held by ad networks; use your device's ad settings and the request options in <a href="https://unity.com/legal/privacy-policy">Unity's privacy policy</a>.</li>
</ul>
<p class="meta">Details: <a href="../privacy/">privacy policy</a>.</p>
</article>"""
    return page("en", "delete/", "Data deletion", b, f"{n} data deletion", g=PR)

for lang in ("en", "tr"):
    write(lang, "", studio(lang))
    write(lang, "snip-and-spa", home(lang))
    write(lang, "snip-and-spa/privacy", privacy(lang))
    write(lang, "snip-and-spa/support", support(lang))
    write(lang, "snip-and-spa/delete", delete(lang))
    write(lang, "penguin-rush", pr_home(lang))
    write(lang, "penguin-rush/privacy", pr_privacy(lang))
    write(lang, "penguin-rush/support", pr_support(lang))
    write(lang, "penguin-rush/delete", pr_delete(lang))
print("ok")
