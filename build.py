"""Builds the Cumulocalus info site (static HTML for GitHub Pages).

    python build.py          # pre-release: "coming soon" Play button
    python build.py --live   # after the Play listing is live: official Google Play badge
"""
import html, os, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
LIVE = "--live" in sys.argv
SITE = "https://cumulocalus.kalmarium.com"
NAME = "Cumulocalus"
EMAIL = "kalmariumservices@gmail.com"
PKG = "com.kalmarium.cumulocalus"
TODAY = "2026-12-23"
TAGLINE = "Your own AI. On your phone, on your server, under your control."
PLAY = "https://play.google.com/store/apps/details?id=%s&referrer=utm_source%%3Dwebsite%%26utm_medium%%3Dhero" % PKG
TITLE = "Cumulocalus - Private AI Chat for Your Own Models"
DESC = ("Cumulocalus is a private AI chat app: one chat for models on your own server or PC "
        "(Ollama, LM Studio, llama.cpp, Open WebUI) or a cloud model with your own key.")
e = lambda s: html.escape(s, quote=True)

FEATURES = [
    ('One chat for every model', 'A single chat screen, whichever model is behind it: a small one on the phone, one on your own server, or a cloud model with your own key. A line under the message box says where your words will go.'),
    ('Your home network', 'Point the app at Ollama, LM Studio, llama.cpp or Open WebUI on a laptop, desktop or NAS. Your messages go to that machine.'),
    ('Cloud with your own key', 'Add your own API key for Anthropic or Azure. The key is encrypted on the phone, and you pay the provider directly.'),
    ('Encrypted on the phone', 'Chats, settings, tasks and logs are encrypted with AES-256. There is no account and no server of ours. One red button erases everything.'),
    ('See what it talks to', "Activity lists every domain and IP address the app's own code reached, for the whole app or one chat, with export. Google's ads and store software cannot be itemised, and the app says so."),
    ('Tools and tasks', 'Connect tool servers (MCP): the model asks before it uses a tool, unless you trust the server. Schedule a question for every hour, day or week.'),
    ('Voice, files and web search', 'Dictate or talk hands-free, attach files, and search the web: built in without an account, or through a service you choose.'),
    ('Share on your network', 'A browser on your Wi-Fi can chat through the phone, encrypted, after you approve it. It is off until you start it.'),
    ('Your chats on all your devices', 'Start on the phone and go on on the laptop. Chats go straight between your own devices, encrypted, with no cloud in between. You can switch it off.'),
    ('Free with one small banner', 'The banner comes from Google AdMob, uses no advertising ID and is never inside a chat. A one-time purchase, Remove ads, turns it off.'),
]
FAQ = [
    ("Can I use the models on my laptop or home server?",
     "Yes, that is a main purpose of the app. If a server such as Ollama, LM Studio, llama.cpp or Open WebUI is reachable from your phone on the same network, you can add its address in Cumulocalus and chat with the models it runs. You need to set the server up and allow connections from your network yourself."),
    ("Does Cumulocalus send my chats anywhere?",
     "Only to the services you set up. With your own LAN server, messages go to that machine. With Anthropic or Azure, they go to that provider using your key, and the provider's terms apply. We run no server that receives your chats and add no analytics of our own. The ads library from Google AdMob collects some device data, described in the privacy policy, but not your message content."),
    ("What does it cost?",
     "The app is free and shows one small ad banner. A one-time Remove ads purchase turns it off. Cloud providers bill you directly for what you use; a model on your own hardware costs only your own electricity."),
    ("Can it run a model on the phone itself?",
     "Yes, small ones. In Settings you can download a model (a few hundred megabytes to about 2 GB) and chat with it with no network. Small models are quick but make mistakes, and speed depends on your phone."),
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
.shots{display:flex;gap:14px;overflow-x:auto;padding:4px 0 14px;scroll-snap-type:x proximity}.shots img{flex:0 0 auto;width:220px;height:440px;border-radius:14px;border:1px solid var(--line);scroll-snap-align:start}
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
<header class="top"><div class="wrap"><a class="mark" href="/">CUMULOCALUS</a></div></header>
{body}
</body>
</html>
"""

def footer():
    more = "\n".join(f'<li><a href="{u}/?utm_source=cumulocalus&amp;utm_medium=footer&amp;utm_campaign=sister">{e(n)}</a> - {e(d)}</li>' for u, n, d in MORE)
    return f"""<footer><div class="wrap">
<p><a href="/privacy-policy.html">Privacy policy</a> - Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p><strong>More from Kalmarium</strong></p>
<ul>
{more}
<li><a href="https://apps.kalmarium.com/?utm_source=cumulocalus&amp;utm_medium=footer">All Kalmarium apps</a></li>
</ul>
<p>Cumulocalus is published by Kalmarium Services B.V., the Netherlands. Version 0.5.0.</p>
<p class="tm">Google Play and the Google Play logo are trademarks of Google LLC.</p>
</div></footer>"""

SHOTS = ['A chat that summarises a lease, with sources', 'The activity page lists every request the app made', 'A tool asks for permission before it runs', 'The list of chats with search and folders', 'Tasks that ask a question at a set time']

def index():
    jsonld = {
        "@context": "https://schema.org", "@type": "MobileApplication", "@id": SITE + "/#app",
        "name": NAME, "operatingSystem": "Android", "applicationCategory": "CommunicationApplication",
        "description": DESC, "url": SITE + "/",
        **({"installUrl": "https://play.google.com/store/apps/details?id=" + PKG} if LIVE else {}),
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "publisher": {"@type": "Organization", "@id": "https://apps.kalmarium.com/#org", "name": "Kalmarium Services", "url": "https://apps.kalmarium.com/"},
    }
    import json
    ld = '<script type="application/ld+json">\n' + json.dumps(jsonld, indent=1) + "\n</script>\n"
    faqld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    ld += '<script type="application/ld+json">\n' + json.dumps(faqld, indent=1) + "\n</script>\n"
    if LIVE:
        btn = f'<a class="badge" href="{e(PLAY)}" aria-label="Get it on Google Play: Cumulocalus" rel="noopener"><img src="/img/google-play-badge.png" alt="Get it on Google Play" width="188" height="56"></a>'
        note = '<p class="note">For Android 8 and later. An early app: version 0.5.0.</p>'
    else:
        btn = '<span class="btn soon">Coming soon to Google Play</span>'
        note = '<p class="note">Version 0.2.0 is an early build for Android.</p>'
    feats = "\n".join(f"<li><strong>{e(t)}</strong><span>{e(d)}</span></li>" for t, d in FEATURES)
    faq = "\n".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    shots = "\n".join(f'<img src="/shots/{n}.webp" width="480" height="960" alt="{e(a)}" loading="lazy">' for n, a in enumerate(SHOTS, 1))
    body = f"""<main>
<div class="hero"><div class="wrap">
<h1>Cumulocalus - Private AI Chat</h1>
<p class="lead">{e(TAGLINE)}</p>
<p>{btn}</p>
{note}
</div></div>
<section><div class="wrap"><h2>Screenshots</h2>
<div class="shots" tabindex="0" role="region" aria-label="Screenshots of Cumulocalus">
{shots}
</div></div></section>
<section><div class="wrap"><h2>What it does</h2>
<ul class="grid">
{feats}
</ul></div></section>
<section><div class="wrap"><h2>Questions</h2>
{faq}
</div></section>
</main>
{footer()}"""
    return page(TITLE, DESC, "/", body, ld)

def privacy():
    body = f"""<main><div class="wrap" style="padding-top:2rem;padding-bottom:1rem">
<h1>Cumulocalus - Privacy Policy</h1>
<p>Last updated: {TODAY}. Applies to Cumulocalus for Android, version 0.2.0 and later.</p>
<p><strong>Who we are.</strong> Cumulocalus is published by Kalmarium Services B.V., the Netherlands ("we"). Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2>1. Summary</h2>
<p>Cumulocalus has no accounts, and we run no server that receives your chats. What you write is stored encrypted on your device and is sent only to the models, search services and tool servers you set up yourself. The free version shows a small banner from Google AdMob, which receives some device data but never your messages. The app has no analytics of our own.</p>

<h2>2. Data that stays on your device</h2>
<p>Chats, settings, saved prompts, tasks, crash reports and the activity log are stored on your phone only, encrypted with AES-256. The key is protected by the Android Keystore. API keys and access tokens are encrypted separately with their own key. Downloaded models are public files and are not encrypted. The app is excluded from Android cloud backup and from transfer to a new phone.</p>
<p>The activity log keeps, for 30 days, which address the app contacted, when, for what purpose and how many bytes were sent. It never holds the content. It covers requests made by the app's own code, not those of the Google software for ads and purchases, and it leaves the phone only if you export it. Exported files are not encrypted.</p>

<h2>3. Data that leaves your device</h2>
<h3>Messages to the models you choose</h3>
<p>When you send a message, the app sends it, with the conversation so far and any file text you attached, to the model you selected. A model on the phone receives it without any network. A server on your own network (for example Ollama, LM Studio, llama.cpp or Open WebUI) receives it on that machine. Anthropic or Azure receives it under your own API key and under that provider's terms and privacy policy. We do not receive a copy.</p>
<h3>Web search</h3>
<p>Off until you set it up. When it is switched on, the text of your question goes to the search service you chose: your own SearXNG server, or Brave Search with your own key.</p>
<h3>Tool servers</h3>
<p>If you add a tool server (MCP), the model can ask it to do something. What is sent is written by the model and can contain words from your chat. The app asks you each time, unless you mark that server as trusted.</p>
<h3>Scheduled tasks</h3>
<p>A task you create sends its question at the time you set, also while the app is closed, to the model, search service and trusted tool servers you chose for it.</p>
<h3>Model downloads</h3>
<p>If you tap Download for a model, the app fetches that file from huggingface.co. Like any web request, it carries your network address. No chat text, account or device id is sent.</p>
<h3>Voice</h3>
<p>The microphone is used only for dictation and voice mode, after you tap a button. With downloaded speech models, audio is processed on the phone and is not stored. Without them, the speech service of your phone is used, on most phones from Google, which may send audio to its provider. We never receive audio.</p>
<h3>Share on my network</h3>
<p>Sharing is off until you start it. While it runs, the phone answers requests that carry the access code, from this phone only or from devices on your local network, as you choose. Messages pass between the phone and the device you let in, and nothing goes to us. Chats made in that browser are stored in that browser. Do not share on public Wi-Fi.</p>
<h3>Advertising</h3>
<p>The free version shows ads from Google AdMob. The app does not use the Android advertising ID and always asks for ads that are not based on you. Google still receives your network address and the approximate location derived from it, device information, an app-level identifier, and how you interact with ads, to show ads, limit their number and prevent fraud. It does not receive your messages. Where the law requires it, you are asked for consent first, and you can change your choice in the app's settings. The one-time Remove ads purchase stops the ads and this data use. Google's policy: <a href="https://policies.google.com/privacy">policies.google.com/privacy</a>.</p>
<h3>Purchases</h3>
<p>Remove ads is processed by Google Play. We never see your payment details, only that the purchase exists.</p>
<h3>Reports you send us</h3>
<p>You can report an AI answer or send a problem report. Your own mail app opens with the text filled in, and nothing is sent until you send the mail. A report of an answer holds your reason, your note, the model name and that one answer. A problem report holds the app version, device model, the last crash and a short technical log, without chat text or keys. We use these mails only to handle your report and delete them when that is done.</p>

<h2>4. AI transparency</h2>
<p>Answers are generated by the AI model you choose, not by us. They can be wrong, out of date or invented, and should not replace professional advice. Check anything important. Every answer has a report button.</p>

<h2>5. Permissions</h2>
<ul>
<li>Network access and network state: to reach the services you set up, ads and purchases.</li>
<li>Microphone: dictation and voice mode, only after you tap the button.</li>
<li>Notifications and foreground service: to show that sharing is on, and to tell you a task is ready. The notification never shows the answer.</li>
<li>Start after restart and keep awake: so scheduled tasks still run.</li>
</ul>

<h2>6. Children</h2>
<p>Cumulocalus is meant for adults. It is not directed at children, and we do not knowingly collect their data.</p>

<h2>7. Your rights and deleting data</h2>
<p>Erase everything in Settings, or uninstalling the app, removes what is stored on your device. Apart from mails you send us, we hold no personal data about you. Under the GDPR you may ask us about access, correction or deletion at <a href="mailto:{EMAIL}">{EMAIL}</a>, and you may complain to your data protection authority. For data held by Google or by a provider you chose, use their account controls.</p>

<h2>8. Website visits</h2>
<p>This website counts page views with a cookie-free script that stores nothing on your device and sends only the page address, the referring website and the country (derived from your network address, which is not kept). It is switched off if your browser sends Do Not Track.</p>

<h2>9. Changes</h2>
<p>We update this page when the app changes what it does with data. The date at the top shows the latest version.</p>
</div></main>
{footer()}"""
    return page("Cumulocalus - Privacy Policy", "Privacy policy for Cumulocalus, a private AI chat app by Kalmarium Services B.V.: no accounts, chats stay on your device, ads from Google AdMob.", "/privacy-policy.html", body)

# promo video
PROMO = '<!-- promo-video --><section class="promo-video" itemscope itemtype="https://schema.org/VideoObject" style="max-width:46rem;margin:2rem auto;padding:0 1rem;box-sizing:border-box;min-width:0"><meta itemprop="name" content="Cumulocalus: Private chat with your own AI models"><meta itemprop="description" content="Cumulocalus is an AI chat app where you choose where the answers come from: a model on your home network, your own Anthropic or Azure OpenAI key, or a small model that runs on the phone. A line under the message box says where your words will go before you send them, and the Activity page lists every address the app&#x27;s own code reached. Chats, settings and logs are encrypted on the phone. The app does not include a model: you connect one or download a small one from inside the app."><meta itemprop="thumbnailUrl" content="https://cumulocalus.kalmarium.com/promo.webp"><meta itemprop="contentUrl" content="https://cumulocalus.kalmarium.com/promo.mp4"><meta itemprop="uploadDate" content="2027-01-01T12:00:00+01:00"><meta itemprop="duration" content="PT30S"><h2>Watch the video</h2><video controls playsinline preload="none" poster="promo.webp" width="1280" height="720" aria-label="Cumulocalus: Private chat with your own AI models" style="display:block;width:100%;max-width:100%;height:auto;aspect-ratio:16/9;border-radius:14px;background:#000"><source src="promo.mp4" type="video/mp4"></video></section><!-- /promo-video -->\n'
PROMO_BEFORE = '<section><div class="wrap"><h2>Screenshots</h2>'


def write(name, text):
    if name == "index.html" and PROMO not in text:
        text = text.replace(PROMO_BEFORE, PROMO + PROMO_BEFORE, 1)
    with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

write("index.html", index())
# privacy-policy.html is edited by hand since the iPhone text was added (2026-12-23); privacy() is older. Do not write it.
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
write("app-ads.txt", "google.com, pub-6479185943494314, DIRECT, f08c47fec0942fa0\n")
write("sitemap.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{SITE}/</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>1.0</priority></url>
  <url><loc>{SITE}/privacy-policy.html</loc><lastmod>{TODAY}</lastmod><changefreq>yearly</changefreq><priority>0.3</priority></url>
</urlset>
""")
write(".nojekyll", "")
write("404.html", page("Page not found - Cumulocalus", "The page you asked for does not exist on the Cumulocalus site.", "/404.html",
      '<main><div class="wrap" style="padding:3rem 1.25rem"><h1>Page not found</h1><p><a href="/">Back to Cumulocalus</a></p></div></main>'))
