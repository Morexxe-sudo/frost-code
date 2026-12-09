# Frost Code

**From idea to running code.** Frost Code is a free code editor for learning to program, made by Mustafa.

**Download:** [getfrostcode.pages.dev](https://getfrostcode.pages.dev)

## What it does

- **Every language a course asks for.** Python, C, C++, Java, JavaScript, TypeScript, PHP, SQL, Dart, Go, Kotlin, Lua, PowerShell and shell scripts run from the editor; Python, C, C++, Java, JavaScript and PHP need nothing else installed, and Go, Kotlin and Lua set themselves up the first time. Rust, C#, Ruby and Perl run when they are installed, and Swift, R, Scala, Haskell, Julia and more are coloured and indented.
- **Write.** Completion that only suggests names that exist, Arabic that stays in order inside code, and a real terminal.
- **Inspect.** Finds the slip before you run, explains it in plain words and shows the fix. Select lines and Explain says what each one does.
- **Run.** One key runs it. Step through a program at any speed and watch every value change.
- **Data and documents.** A CSV opens as a table, a database as its tables, and your program still reads the same file. Pictures, PDFs, Word documents, PowerPoint slides, LibreOffice files, sound, video, fonts, zips, Markdown, Jupyter notebooks and Excel workbooks open right beside your code.
- **Ask.** A tutor beside your code reviews, writes and edits, in English or Arabic, and its changes merge with yours. Offline models work with no internet.
- **Build.** Web pages with a live preview, charts, servers, games and phone apps. For classes, exam mode keeps the questions sealed until the day and collects signed hand-ins.

## Using it

1. Download the installer from [getfrostcode.pages.dev](https://getfrostcode.pages.dev) (Windows 10 and 11, 64-bit; a Windows 7 build is offered too).
2. Run `Frost-Code-<version>-Setup.exe`. If Windows says it protected your PC, choose **More info**, then **Run anyway**.
3. After that, Frost Code updates itself: **Settings → Computer → Check for updates**. Updates are small patches with only what changed.

On Linux (64-bit), choose **Download for Linux** on the site and pick your kind of file: the AppImage (any distribution), a .deb (Ubuntu, Debian, Mint), .rpm (Fedora, openSUSE), .pacman (Arch, Manjaro) or a .tar.gz.

On a phone: on an iPhone or iPad, open [getfrostcode.pages.dev/app](https://getfrostcode.pages.dev/app/) in Safari, tap **Share**, then **Add to Home Screen**. On Android, download the app from the site (11 MB). Python, JavaScript and web pages run on the phone itself, with no internet too.

Installers are published as releases of [Morexxe-sudo/frostcore-updates](https://github.com/Morexxe-sudo/frostcore-updates/releases).

## License

Frost Code is **free for personal, educational and classroom use**, and you may share the unmodified installer free of charge.
It is not open source: selling it, modifying it or redistributing changed copies is not allowed. See [LICENSE](LICENSE) for the full terms,
[Privacy](https://getfrostcode.pages.dev/privacy) for what the app and site collect (no tracking, no ads), and
[Credits](https://getfrostcode.pages.dev/credits) for the open-source components it is built on, each under its own license.

© 2026 Mustafa. All rights reserved.

## This repository

The website, hosted on Cloudflare Pages:

| Path | What |
|---|---|
| `public/` | The site: one page (`index.html`, no frameworks, about 60 KB with fonts), the legal pages, `llms.txt` for AI assistants |
| `functions/` | Pages Functions: `/api/versions`, `/api/ticket` and `/download/<version>`, which counts downloads in a signed cookie and redirects to the installer on GitHub |
| `make_pages.py` | Builds the License, Privacy and Credits pages |
| `public/app/`, `public/phone/` | The phone versions (the web app and the Android APK), built from the app's source by `tools/web/site.sh` in the app's repository; not kept in git |
| `functions/api/relay.js` | The web app's requests to AI providers (they don't accept calls from a web page): only the providers the app lists, the user's key passed through, nothing kept |

Deploy: `npx wrangler pages deploy public --project-name getfrostcode --branch main` (the `DL_KEY` secret signs tickets and the download count).
New releases appear on the site by themselves (the functions read the update channel's manifests, and `linux.json` there for the Linux installers, which `tools/desktop/publish_update.sh` writes); `public/versions.json` keeps the older ones.
