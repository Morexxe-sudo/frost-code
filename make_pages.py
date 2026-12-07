"""Builds the legal pages (license, privacy, credits) from one header and footer. Run: python3 make_pages.py"""
import pathlib

OUT = pathlib.Path(__file__).parent / 'public'
UPDATED = '8 December 2026'

HEAD = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Frost Code</title><meta name="description" content="{desc}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/legal.css"></head>
<body>
<header><a href="/" aria-label="Frost Code home"><svg viewBox="-4 18 118 78" aria-hidden="true"><path fill="currentColor" d="M44 23-2 92H110L67 44 62 36.5 58 37.5 53 31Z"/></svg>Frost Code</a>
<nav>{nav}</nav></header>
<main>
<h1>{title}</h1>
<p class="meta">Last updated {updated}</p>
'''
FOOT = '''</main>
<footer><span>© 2026 Mustafa. Frost Code is free for personal and classroom use.</span><a href="/">Download</a><a href="/license">License</a><a href="/privacy">Privacy</a><a href="/credits">Credits</a><a href="https://github.com/Morexxe-sudo/frost-code" rel="noopener">GitHub</a></footer>
</body></html>
'''

LICENSE = '''
<div class="ar" lang="ar"><p><b>ملخص بالعربية:</b> يمكنك تنزيل Frost Code واستخدامه مجانًا لنفسك وفي المدارس والجامعات، ومشاركة المثبّت الأصلي دون تعديل ودون مقابل. لا يجوز بيعه أو تعديله وإعادة نشره أو نسبه لغيرك. البرنامج يُقدَّم «كما هو» دون أي ضمان. النص الإنجليزي أدناه هو المرجع.</p></div>

<p>This license is an agreement between you and Mustafa, the author of Frost Code ("I", "me"). By installing or using Frost Code you accept it. If you do not accept it, do not install or use Frost Code.</p>

<h2>1. What you may do</h2>
<ul>
<li>Download, install and use Frost Code free of charge, on as many computers as you like, for personal, educational and classroom use.</li>
<li>Schools, colleges, universities and training centres may install it on their computers and use it in classes and exams.</li>
<li>Share the <b>unmodified</b> installer with others, free of charge (for example on a USB drive for a class), as long as this license goes with it.</li>
<li>Use, sell and publish the programs, files and other work you create with Frost Code. Your work is yours.</li>
</ul>

<h2>2. What you may not do</h2>
<ul>
<li>Sell, rent, lease or sublicense Frost Code, or charge for distributing it.</li>
<li>Modify Frost Code, or distribute modified copies, repackaged installers or parts of it.</li>
<li>Reverse engineer, decompile or disassemble it, except where the law allows this despite this restriction.</li>
<li>Remove or change any copyright, license or attribution notice.</li>
<li>Use the names "Frost Code" or "FROSTCORE", the mountain logo or the launch film in a way that suggests your product, service or copy comes from me or is endorsed by me.</li>
<li>Use Frost Code to break the law, to cheat in an exam you are not allowed help in, or to get around an exam's rules.</li>
</ul>

<h2>3. Ownership</h2>
<p>Frost Code, including its code, design, icons, the Frost Shard typeface, the launch film and this website, is © 2026 Mustafa, all rights reserved, except for the third-party components listed on the <a href="/credits">Credits</a> page. Those components remain the property of their authors and are licensed to you under their own licenses, which take precedence over this one for those components.</p>

<h2>4. The AI assistant and online services</h2>
<p>Frost Code can connect to AI models run by other companies (for example OpenAI, Google, DeepSeek, OpenRouter or OpenCode) and to package registries (such as PyPI and Maven Central). When you use them, their own terms and privacy policies apply, and you are responsible for any account or key you provide. AI answers and suggested code can be wrong, incomplete or insecure: review and test everything before you rely on it. Offline models run on your own computer.</p>

<h2>5. Exam mode</h2>
<p>Exam files are created by teachers, who are responsible for using exam mode lawfully and fairly, including telling students what is recorded. See the <a href="/privacy">Privacy</a> page for what an exam records.</p>

<h2>6. Updates</h2>
<p>Frost Code can check for, download and install updates. Updates are covered by this license unless they come with a different one.</p>

<h2>7. No warranty</h2>
<p>FROST CODE IS PROVIDED "AS IS" AND "AS AVAILABLE", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, ACCURACY AND NON-INFRINGEMENT. I do not promise that it will be free of errors, work without interruption, or keep your files safe: keep backups of work that matters.</p>

<h2>8. Limitation of liability</h2>
<p>TO THE FULLEST EXTENT THE LAW ALLOWS, I AM NOT LIABLE FOR ANY INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL OR PUNITIVE DAMAGES, OR FOR ANY LOSS OF DATA, GRADES, PROFITS OR OPPORTUNITIES, ARISING FROM YOUR USE OF OR INABILITY TO USE FROST CODE, EVEN IF I WAS TOLD THEY WERE POSSIBLE. Because Frost Code is free, my total liability for any claim is limited to zero, or to the smallest amount the law permits where it does not allow zero. Some places do not allow these limits, so they may not apply to you in full.</p>

<h2>9. Ending this license</h2>
<p>This license ends automatically if you break it. When it ends, stop using Frost Code and delete your copies. Sections 3, 7, 8 and 10 continue after it ends.</p>

<h2>10. General</h2>
<ul>
<li>I may change this license for future versions. The version that came with your copy applies to that copy.</li>
<li>If any part of this license cannot be enforced, the rest still applies.</li>
<li>This license is the whole agreement between us about Frost Code. Not enforcing a term is not a waiver of it.</li>
<li>Questions and permission requests: open an issue at <a href="https://github.com/Morexxe-sudo/frost-code/issues">github.com/Morexxe-sudo/frost-code</a>.</li>
</ul>
'''

PRIVACY = '''
<div class="ar" lang="ar"><p><b>ملخص بالعربية:</b> لا يجمع هذا الموقع ولا التطبيق أي بيانات تتبّع أو إعلانات. يستخدم الموقع ملف تعريف ارتباط واحدًا لعدّ التنزيلات اليومية فقط. ملفاتك تبقى على جهازك، ولا يُرسل التطبيق شيئًا إلا عندما تطلب ذلك: البحث عن التحديثات، أو تنزيل مكتبة، أو سؤال مساعد ذكاء اصطناعي تختاره بنفسك.</p></div>

<p>Short version: no ads, no analytics, no tracking, no accounts. Your files stay on your computer.</p>

<h2>This website</h2>
<ul>
<li><b>No analytics or trackers.</b> The site loads nothing from other companies: no fonts, scripts or pixels from third parties.</li>
<li><b>One cookie, for downloads.</b> When you download, the site sets a cookie named <code>fcd</code> that holds today's date and a count, signed so it cannot be edited. It is used only to keep the download service fair and expires after two days. It contains nothing that identifies you.</li>
<li><b>Your language choice</b> (English or Arabic) is saved in your own browser's local storage. It never leaves your browser.</li>
<li><b>Hosting.</b> The site is served by Cloudflare Pages, and the installer itself is downloaded from GitHub. Like any web server, they process your IP address and browser details to deliver the files, under their own privacy policies (<a href="https://www.cloudflare.com/privacypolicy/">Cloudflare</a>, <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub</a>). I do not keep logs of who downloads.</li>
</ul>

<h2>The Frost Code app</h2>
<p>Frost Code works on your computer. It has no telemetry, crash reporting or usage tracking. It connects to the internet only for these things:</p>
<table>
<tr><th>WHAT</th><th>WHEN</th><th>SENT TO</th></tr>
<tr><td>Checking for updates</td><td>At start, every 3 hours, or when you click Check for updates</td><td>GitHub (the update list and files)</td></tr>
<tr><td>The AI assistant</td><td>Only when you send it a message. Your message and the code it needs go to the model you chose</td><td>The provider you chose (for example OpenAI, Google, DeepSeek, OpenRouter, OpenCode). Offline models send nothing</td></tr>
<tr><td>Libraries and tools</td><td>When you install a library or a program needs one</td><td>PyPI, Maven Central, GitHub and the tool's official download site, or a mirror you pick</td></tr>
<tr><td>Offline models</td><td>When you download one</td><td>Hugging Face or its mirror</td></tr>
<tr><td>Web and Flutter previews</td><td>When you run a page or Flutter app that loads things from the internet</td><td>Whatever your page loads; Flutter code is compiled by DartPad's service</td></tr>
</table>
<p>API keys you enter are stored on your computer and sent only to the provider they belong to.</p>

<h2>Frost Code on a phone</h2>
<p>The phone version (the web app at <code>/app</code> and the Android app) keeps your files, settings and keys in the phone's own storage, for this site only. Nothing is uploaded. Python and the app are kept on the phone after the first visit. It connects to the internet for:</p>
<table>
<tr><th>WHAT</th><th>WHEN</th><th>SENT TO</th></tr>
<tr><td>The app and Python</td><td>The first visit, and when an update is out</td><td>This site (Cloudflare Pages). The Android app carries both inside and skips this</td></tr>
<tr><td>Extra Python libraries</td><td>When a program imports one that is not built in (numpy, for example)</td><td>jsDelivr, the CDN that serves Pyodide's libraries</td></tr>
<tr><td>The AI assistant and voice typing</td><td>Only when you send a message or use the microphone with a Whisper key</td><td>The provider you chose, through this site's relay (<code>/api/relay</code>): AI services don't accept calls straight from a web page. The relay passes your request and key on and the answer back; it stores and logs neither</td></tr>
<tr><td>Voice typing without a key</td><td>When you tap the microphone</td><td>Your phone's own speech service (Apple's on iPhone, Google's or the maker's on Android), under its own privacy policy</td></tr>
</table>

<h2>Exam mode</h2>
<p>Exam mode is used only when a teacher gives you an exam file. During that exam, Frost Code records pastes from outside the app, switches away from the window, network changes, questions to and answers from the AI assistant, snapshots of your code every 30 seconds, and the Wi-Fi networks nearby (to tell rooms apart). These go into a sealed hand-in file, encrypted so that only that teacher can open it. Frost Code does not send it anywhere by itself: you hand it in.</p>

<h2>Children</h2>
<p>Frost Code is made for students, including school students. It needs no account and collects no personal information, so it is suitable for classrooms.</p>

<h2>Changes and questions</h2>
<p>If this changes, this page will say so and show a new date. Questions: open an issue at <a href="https://github.com/Morexxe-sudo/frost-code/issues">github.com/Morexxe-sudo/frost-code</a>.</p>
'''

ROWS = [
    ('Electron, Chromium', 'The app window', 'MIT; Chromium: BSD-3-Clause and others (LICENSES.chromium.html in the app folder)'),
    ('Node.js 24', 'The app, and running JavaScript', 'MIT'),
    ('CodeMirror 6, Lezer', 'The editor', 'MIT'),
    ('xterm.js', 'The terminal', 'MIT'),
    ('node-pty, electron-updater, undici', 'Terminal, updates, network', 'MIT'),
    ('Python 3.14', 'Running Python', 'PSF License'),
    ('Pyodide 314.0.8', 'Python in the phone version (Python compiled to WebAssembly)', 'MPL-2.0; its bundled CPython: PSF License'),
    ('NumPy, pandas, SciPy, scikit-learn, Matplotlib, Pillow, fontTools, Pygments, Dulwich', 'Python libraries in the course pack', 'BSD-3-Clause, PSF-based, MIT-CMU, MIT, BSD-2-Clause, Apache-2.0'),
    ('llvm-mingw (Clang, LLVM, mingw-w64)', 'Compiling C and C++ on Windows', 'Apache-2.0 with LLVM Exception; mingw-w64: ZPL and public domain'),
    ('Tiny C Compiler', 'Quick C runs', 'LGPL-2.1'),
    ('BusyBox (w32)', 'Small shell tools', 'GPL-2.0'),
    ('Eclipse Temurin JRE 21', 'Running Java', 'GPL-2.0 with Classpath Exception'),
    ('Eclipse Compiler for Java (ecj)', 'Compiling Java', 'EPL-2.0'),
    ('PHP', 'Running PHP', 'PHP License 3.01'),
    ('SQLite', 'Databases and SQL', 'Public domain'),
    ('llama.cpp, ggml', 'Offline AI models', 'MIT'),
    ('IBM Plex Sans, Plex Sans Arabic, Plex Mono', 'Interface fonts', 'SIL Open Font License 1.1'),
    ('JetBrains Mono, Inter, Fraunces, Departure Mono', 'Fonts', 'SIL Open Font License 1.1'),
    ('esbuild', 'Building the app', 'MIT'),
]

CREDITS = '''
<div class="ar" lang="ar"><p><b>ملخص بالعربية:</b> صمّم مصطفى Frost Code وصنعه. ويعتمد على برامج مفتوحة المصدر رائعة، كلٌّ منها تحت ترخيصه الخاص، وهي مذكورة أدناه مع الشكر لأصحابها.</p></div>

<h2>Made by</h2>
<p><b>Mustafa</b> designed and made Frost Code: the app, its tutor and its tools, the Glass look and the mountain, the Frost Shard typeface, the launch film and this website.</p>

<h2>Built on the work of others</h2>
<p>Frost Code stands on excellent open-source software. Each component keeps its own license, and nothing in the Frost Code license limits your rights under them. Thank you to everyone who made them.</p>
<table>
<tr><th>COMPONENT</th><th>USED FOR</th><th>LICENSE</th></tr>
{rows}
</table>
<p>Libraries you install from inside the app (from PyPI, Maven Central or GitHub) come under their own licenses, shown on their project pages.</p>
<p><b>Source code for GPL and LGPL components</b> (BusyBox, Tiny C Compiler, the Temurin JRE) is available from their projects:
<a href="https://github.com/rmyorston/busybox-w32">busybox-w32</a>, <a href="https://repo.or.cz/tinycc.git">tinycc</a>, <a href="https://github.com/adoptium/jdk21u">Temurin JDK 21</a>. If you need the exact source for a release, open an issue and it will be provided.</p>

<h2>Names and marks</h2>
<p>Python is a trademark of the Python Software Foundation. Java is a trademark of Oracle. Windows is a trademark of Microsoft. AI model and company names mentioned in the app or the launch film belong to their owners and are used only to name the services Frost Code can connect to. Frost Code is not affiliated with or endorsed by any of them.</p>
'''

PAGES = [
    ('license', 'License', 'The Frost Code license: free for personal and classroom use.', LICENSE),
    ('privacy', 'Privacy', 'What the Frost Code website and app collect: no tracking, no ads.', PRIVACY),
    ('credits', 'Credits', 'Who made Frost Code, and the open-source software it is built on.', CREDITS.replace('{rows}', '\n'.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in ROWS))),
]

for slug, title, desc, body in PAGES:
    nav = ''.join(f'<a href="/{s}"{" aria-current=\"page\"" if s == slug else ""}>{t}</a>' for s, t, _, _ in PAGES)
    (OUT / f'{slug}.html').write_text(HEAD.format(title=title, desc=desc, nav=nav, updated=UPDATED) + body + FOOT)
    print('wrote', slug)
