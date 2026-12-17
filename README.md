# Securing a Business Network – Joe's Auto Body

Project 1 of the Udacity **Introduction to Cybersecurity** Nanodegree (nd545).

Joe's Auto Body uses one Windows 11 PC for its business data. Former employees used it for
games, music and other non-work activities, and Joe suspects that someone broke in and is
transferring files over the internet. The task: investigate the PC, secure it following
industry best practices, and document everything in a security report.

All work was done on the Udacity Cloud Lab VM **JoesGaragePC** (Windows 11 Pro 23H2) on
December 17, 2026. Every finding and change is backed by a screenshot from that VM.

**Report (PDF):** [`report/davisdsuess_Securing_a_Business_Network.pdf`](report/davisdsuess_Securing_a_Business_Network.pdf)

## What was found and fixed

| Area | Before | After |
|---|---|---|
| Firewall | Off for Domain, Private and Public | On for all profiles, inbound blocked by default |
| Accounts | Admin account `Hacker`, unknown account `Frank`; Jane was admin, A User was not | `Hacker` and `Frank` deleted; only `JoesAuto` and `AUser` are admins |
| UAC | Never notify | Notify me only when apps try to make changes (default) |
| Remote access / file transfer | RealVNC Server, IIS and FTP server running; Remote Assistance allowed | VNC uninstalled; W3SVC, FTP and VNC services stopped and disabled; Remote Assistance off |
| Applications | Spotify, VLC, MediaMonkey, Solitaire, Xbox apps, installers in Downloads | Removed (40 → 32 apps); Chrome is the default browser |
| Password policy | Min. length 0, no complexity, 42 days, no history, lockout after 10 | 8 characters, complexity, 120 days, 5 remembered, lockout after 5 for 15 min; logon/account auditing on |
| App & browser control | Potentially unwanted app blocking off | All reputation-based protection on |
| Removable media | AutoPlay on for all media | AutoPlay off, removable drives: ask every time |
| Files | `Hacker` had an explicit permission on `JoesWork` | `JoesWork` limited to Joe and Jane; `Business Files` shared with Joe and Jane only |
| Antivirus | Last scan June 2025 | Signatures updated, quick scan: 0 threats |

A logon warning banner ("Joes Auto Body – Authorized Use Only") was added as well.

## Notes

- **Remote Desktop** is still enabled on the lab VM: it is the only way to reach the cloud
  lab, and its firewall rule was enabled before the firewall was switched on. On Joe's real
  PC it should be switched off (Settings → System → Remote Desktop), as the report explains.
- **7-Zip encryption (5.B):** the report documents the method (7z, AES-256, encrypted file
  names) with the prepared dialog. The password from the template is not reproduced here.

## Repository layout

```
report/       PDF for submission and the HTML it is printed from
screenshots/  all evidence from the lab VM (01–24 reconnaissance, 30–39 securing the PC,
              40–48 access, 50–59 applications, 60–67 files and folders)
tools/        build_report.py – generates report/report.html
```

Rebuild the report:

```bash
python3 tools/build_report.py
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new \
  --no-pdf-header-footer --print-to-pdf=report/davisdsuess_Securing_a_Business_Network.pdf \
  "file://$PWD/report/report.html"
```

The Udacity project template itself is not included in this repository.
