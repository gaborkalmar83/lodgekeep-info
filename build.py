"""Builds the Lodgekeep info site (static HTML for GitHub Pages).

    python build.py          # pre-release: "coming soon" Play button
    python build.py --live   # after the Play listing is live: official Google Play badge
"""
import html, os, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
LIVE = "--live" in sys.argv
SITE = "https://lodgekeep.kalmarium.com"
NAME = "Lodgekeep"
EMAIL = "kalmariumservices@gmail.com"
PKG = "com.kalmarium.lodgekeep"
TODAY = "2026-12-18"
TAGLINE = "Your own AI. On your phone, on your server, under your control."
PLAY = "https://play.google.com/store/apps/details?id=%s&referrer=utm_source%%3Dwebsite%%26utm_medium%%3Dhero" % PKG
TITLE = "Lodgekeep - Private AI Chat for Your Own Models"
DESC = ("Lodgekeep is a private AI chat app: one chat for models on your own server or laptop "
        "(Ollama, LM Studio, llama.cpp, Open WebUI) or a cloud model with your own key.")
e = lambda s: html.escape(s, quote=True)

FEATURES = [
    ("One chat for every model", "A single chat screen, whichever model is behind it. Switch between your own server and a cloud provider without changing how you work."),
    ("Your home network", "Point the app at Ollama, LM Studio, llama.cpp or Open WebUI running on a laptop, desktop or NAS on your local network. Your messages go to that machine and nowhere else."),
    ("Cloud with your own key", "Prefer a hosted model? Add your own API key for Anthropic or Azure. The key is stored in the Android Keystore, and you pay the provider directly."),
    ("Models on the phone", "Download a small open model (Apache 2.0, from huggingface.co) and chat with it on the phone itself, with no network. Speed and quality depend on your phone."),
    ("Share on your network", "Start sharing when you want to: a browser or another app on your Wi-Fi can chat with a model on the phone or on your laptop, through a simple web page or an OpenAI-compatible API, protected by an access code. It is off until you start it."),
    ("No account", "There is no sign-up and no Lodgekeep server. Chats and settings stay on your device."),
    ("Free with ads", "Lodgekeep is free and shows ads from Google AdMob. An optional one-time Remove ads purchase is planned through Google Play."),
]
PLANNED = [
    "Voice input and spoken answers",
    "Web search",
    "Chatting with your own files",
]
FAQ = [
    ("Can I use the models on my laptop or home server?",
     "Yes, that is a main purpose of the app. If a server such as Ollama, LM Studio, llama.cpp or Open WebUI is reachable from your phone on the same network, you can add its address in Lodgekeep and chat with the models it runs. You need to set the server up and allow connections from your network yourself."),
    ("Does Lodgekeep send my chats anywhere?",
     "Only to the server you configure. With your own LAN server, messages go to that machine. With Anthropic or Azure, they go to that provider using your key, and the provider's terms apply. We run no server that receives your chats and add no analytics of our own. The ads library from Google AdMob collects some device data, described in the privacy policy, but not your message content."),
    ("What does it cost?",
     "The app is free and shows ads. A one-time Remove ads purchase is planned. Cloud providers bill you directly for what you use; a model on your own hardware costs only your own electricity."),
    ("Can it run a model on the phone itself?",
     "Yes, small ones. In Settings you can download a model (a few hundred megabytes to about 2 GB) and chat with it with no network. Small models are quick but make mistakes, and speed depends on your phone. Voice, web search and chatting with files are planned but not available today."),
    ("Are the answers correct?",
     "Not always. AI models can be wrong, out of date or make things up, so check anything important before you rely on it."),
]
MORE = [
    ("https://tutor.kalmarium.com", "Bilingua Tutor", "AI language tutor with a grammar map"),
    ("https://bilingua.kalmarium.com", "Bilingua", "bilingual book reader"),
    ("https://intercom.kalmarium.com", "Lazy Intercom", "family intercom app"),
    ("https://netcheck.kalmarium.com", "Ultimate Network Troubleshooter", "WiFi analyzer and network tools"),
    ("https://prep4cert.kalmarium.com", "Prep 4 Cert", "Microsoft exam practice"),
    ("https://lingua.kalmarium.com", "Lingua Pairs", "language memory game"),
    ("https://knowdrop.kalmarium.com", "Knowdrop", "daily trivia quiz"),
    ("https://tankageddon.kalmarium.com", "Tankageddon", "offline tank shooter"),
]

CSS = """:root{--bg:#F4F1EA;--surface:#EBE6DA;--ink:#1A1A18;--muted:#55524A;--accent:#7A2E2A;--line:#D6D0C2;--onaccent:#F4F1EA}
@media (prefers-color-scheme:dark){:root{--bg:#111315;--surface:#1C1F22;--ink:#E6E3DC;--muted:#A09C93;--accent:#D9A441;--line:#2C3034;--onaccent:#111315}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--accent)}a:focus-visible,.btn:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
.wrap{max-width:46rem;margin:0 auto;padding:0 1.25rem}
header.top{border-bottom:1px solid var(--line);padding:1rem 0}
.mark{font:600 .95rem ui-monospace,SFMono-Regular,Consolas,monospace;letter-spacing:.32em;color:var(--ink);text-decoration:none}
.hero{padding:3.5rem 0 2.5rem;border-bottom:1px solid var(--line)}
h1{font-size:clamp(1.9rem,6vw,2.7rem);line-height:1.15;margin:0 0 1rem;letter-spacing:-.01em}
.lead{font-size:1.15rem;color:var(--muted);margin:0 0 1.5rem}
.btn{display:inline-block;border:1px solid var(--accent);border-radius:4px;padding:.7rem 1.2rem;font-weight:600;text-decoration:none;background:var(--accent);color:var(--onaccent)}
.btn.soon{background:transparent;color:var(--accent)}
.badge img{height:56px;width:auto;display:block}
.note{font-size:.9rem;color:var(--muted);margin:.8rem 0 0}
section{padding:2.2rem 0;border-bottom:1px solid var(--line)}
h2{font-size:1.3rem;margin:0 0 1rem}
.grid{display:grid;gap:0;margin:0;padding:0;list-style:none}
.grid li{padding:.9rem 0;border-top:1px solid var(--line)}.grid li:first-child{border-top:0;padding-top:0}
.grid strong{display:block}.grid span{color:var(--muted)}
.planned{background:var(--surface);border:1px solid var(--line);border-radius:4px;padding:1rem 1.25rem}
.planned ul{margin:.5rem 0 0;padding-left:1.2rem}
details{border-top:1px solid var(--line);padding:.8rem 0}details:first-of-type{border-top:0}
summary{cursor:pointer;font-weight:600}details p{margin:.6rem 0 0;color:var(--muted)}
footer{padding:2rem 0 3rem;color:var(--muted);font-size:.92rem}
footer ul{list-style:none;padding:0;margin:.5rem 0 1.5rem}footer li{margin:.2rem 0}
.tm{font-size:.8rem}
h3{font-size:1.05rem;margin:1.6rem 0 .4rem}
"""

def page(title, desc, path, body, extra_head="", h1=True):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="color-scheme" content="light dark">
<style>{CSS}</style>
{extra_head}<script defer src="https://overwatch.kalmarium.com/h.js" data-app="lodgekeep"></script>
</head>
<body>
<header class="top"><div class="wrap"><a class="mark" href="/">LODGEKEEP</a></div></header>
{body}
</body>
</html>
"""

def footer():
    more = "\n".join(f'<li><a href="{u}/?utm_source=lodgekeep&amp;utm_medium=footer&amp;utm_campaign=sister">{e(n)}</a> - {e(d)}</li>' for u, n, d in MORE)
    return f"""<footer><div class="wrap">
<p><a href="/privacy-policy.html">Privacy policy</a> - Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p><strong>More from Kalmarium</strong></p>
<ul>
{more}
<li><a href="https://apps.kalmarium.com/?utm_source=lodgekeep&amp;utm_medium=footer">All Kalmarium apps</a></li>
</ul>
<p>Lodgekeep is published by Kalmarium Services B.V., the Netherlands. Version 0.1.0 is an early build.</p>
<p class="tm">Google Play and the Google Play logo are trademarks of Google LLC.</p>
</div></footer>"""

def index():
    jsonld = {
        "@context": "https://schema.org", "@type": "MobileApplication", "@id": SITE + "/#app",
        "name": NAME, "operatingSystem": "Android", "applicationCategory": "CommunicationApplication",
        "description": DESC, "url": SITE + "/",
        "installUrl": "https://play.google.com/store/apps/details?id=" + PKG,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "publisher": {"@type": "Organization", "@id": "https://apps.kalmarium.com/#org", "name": "Kalmarium Services", "url": "https://apps.kalmarium.com/"},
    }
    import json
    ld = '<script type="application/ld+json">\n' + json.dumps(jsonld, indent=1) + "\n</script>\n"
    faqld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    ld += '<script type="application/ld+json">\n' + json.dumps(faqld, indent=1) + "\n</script>\n"
    if LIVE:
        btn = f'<a class="badge" href="{e(PLAY)}" aria-label="Get it on Google Play: Lodgekeep" rel="noopener"><img src="/img/google-play-badge.png" alt="Get it on Google Play" width="188" height="56"></a>'
        note = ""
    else:
        btn = f'<a class="btn soon" href="{e(PLAY)}" rel="noopener">Coming soon to Google Play</a>'
        note = '<p class="note">Version 0.1.0 is an early build for Android.</p>'
    feats = "\n".join(f"<li><strong>{e(t)}</strong><span>{e(d)}</span></li>" for t, d in FEATURES)
    planned = "\n".join(f"<li>{e(p)}</li>" for p in PLANNED)
    faq = "\n".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    body = f"""<main>
<div class="hero"><div class="wrap">
<h1>Lodgekeep - Private AI Chat</h1>
<p class="lead">{e(TAGLINE)}</p>
<p>{btn}</p>
{note}
</div></div>
<section><div class="wrap"><h2>What it does</h2>
<ul class="grid">
{feats}
</ul></div></section>
<section><div class="wrap"><h2>On the roadmap</h2>
<div class="planned"><p>These are planned and not available in version 0.1.0:</p>
<ul>
{planned}
</ul></div></div></section>
<section><div class="wrap"><h2>Questions</h2>
{faq}
</div></section>
</main>
{footer()}"""
    return page(TITLE, DESC, "/", body, ld)

def privacy():
    body = f"""<main><div class="wrap" style="padding-top:2rem;padding-bottom:1rem">
<h1>Lodgekeep - Privacy Policy</h1>
<p>Last updated: {TODAY}. Applies to Lodgekeep for Android, version 0.1.0 and later.</p>
<p><strong>Who we are.</strong> Lodgekeep is published by Kalmarium Services B.V., the Netherlands ("we"). Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2>1. Summary</h2>
<p>Lodgekeep has no accounts and we run no server that receives your chats. Your chats and settings stay on your device. The app sends your messages only to the model you choose: a model running on the phone itself, your own machine on your local network, or a cloud provider (Anthropic or Azure) using your own API key. The free version shows ads from Google AdMob, which collects some device data but not the content of your messages.</p>

<h2>2. Data that stays on your device</h2>
<p>Your conversations, the list of servers you configure and your settings are stored on your phone. API keys are stored in the Android Keystore. Uninstalling the app removes this data from the device. If Android backup is switched on for your phone, Android may include app data in your Google backup.</p>

<h2>3. Data that leaves your device</h2>
<h3>Messages to the servers you choose</h3>
<p>When you send a message, the app sends it, with the conversation so far, to the server you selected. We do not choose or add any destination ourselves. If you select a server on your own network (for example Ollama, LM Studio, llama.cpp or Open WebUI), the data goes to that machine and its owner, usually you. If you select Anthropic or Azure with your own API key, the data goes to that provider and is handled under that provider's terms and privacy policy. Please read them before use. We do not receive a copy.</p>
<h3>Model downloads</h3>
<p>If you tap Download for a model on the phone, the app fetches that file from huggingface.co. Like any web request, it carries your network address; no chat text, account or device id is sent. The file is checked against its published size and fingerprint and stored in the app's private folder, and you can delete it in the app.</p>
<h3>Share on my network</h3>
<p>Sharing is off until you start it. While it runs, the phone answers requests that carry the access code, from this phone only or from devices on your local network, as you choose. Messages pass between the phone and the device you let in. Nothing goes to us. The connection is plain http inside your network, so do not share on public Wi-Fi. Cloud keys are never shared. Sharing stops when you stop it or close the app process.</p>
<h3>Advertising</h3>
<p>Ads are served by Google AdMob. Google receives your advertising ID, device information (such as model, operating system version and app version), approximate location derived from your network address, and how you interact with ads. It does not receive the content of your messages. In the EEA, the UK and Switzerland you are asked for consent through Google's consent message before personalised ads are used, and you can change your choice later in the app's privacy options. You can also reset or delete your advertising ID in Android settings. A one-time Remove ads purchase is planned; it will remove ads and this data use. Google's policy: <a href="https://policies.google.com/privacy">policies.google.com/privacy</a>.</p>
<h3>Purchases</h3>
<p>When the Remove ads purchase is offered, it is processed by Google Play. We never see your payment details, only confirmation that the purchase exists.</p>

<h2>4. AI transparency</h2>
<p>Answers in Lodgekeep are generated by the AI model you connect, not by us. They can be wrong, out of date or invented, and should not replace professional advice. Check anything important. Which model answers depends entirely on the server you configure.</p>

<h2>5. Permissions</h2>
<ul>
<li>Network access: to reach the servers you configure and to load ads.</li>
<li>Network state: to check whether a connection is available.</li>
<li>Foreground service and notifications: while you share on your network, a notification shows that it is on and lets you stop it.</li>
</ul>

<h2>6. Children</h2>
<p>Lodgekeep is not directed at children under 16 and we do not knowingly collect their data.</p>

<h2>7. Your rights and deleting data</h2>
<p>We hold no personal data about you on our servers. Uninstalling the app removes the data stored on your device. Under the GDPR you may ask us about access, correction or deletion at <a href="mailto:{EMAIL}">{EMAIL}</a>. For data held by Google or by the AI provider you chose, use their account controls.</p>

<h2>8. Website visits</h2>
<p>This website counts page views with a cookie-free script that stores nothing on your device and sends only the page address, the referring website and the country (derived from your network address, which is not kept). It is switched off if your browser sends Do Not Track.</p>

<h2>9. Changes</h2>
<p>We update this page when the app changes what it does with data. The date at the top shows the latest version.</p>
</div></main>
{footer()}"""
    return page("Lodgekeep - Privacy Policy", "Privacy policy for Lodgekeep, a private AI chat app by Kalmarium Services B.V.: no accounts, chats stay on your device, ads from Google AdMob.", "/privacy-policy.html", body)

def write(name, text):
    with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

write("index.html", index())
write("privacy-policy.html", privacy())
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
write("app-ads.txt", "google.com, pub-6479185943494314, DIRECT, f08c47fec0942fa0\n")
write("sitemap.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{SITE}/</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>1.0</priority></url>
  <url><loc>{SITE}/privacy-policy.html</loc><lastmod>{TODAY}</lastmod><changefreq>yearly</changefreq><priority>0.3</priority></url>
</urlset>
""")
write(".nojekyll", "")
write("404.html", page("Page not found - Lodgekeep", "The page you asked for does not exist on the Lodgekeep site.", "/404.html",
      '<main><div class="wrap" style="padding:3rem 1.25rem"><h1>Page not found</h1><p><a href="/">Back to Lodgekeep</a></p></div></main>'))
