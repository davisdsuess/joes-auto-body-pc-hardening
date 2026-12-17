"""Build the security report (HTML) that follows the Udacity project template.

Usage:  python tools/build_report.py  ->  report/report.html
The PDF is printed from that HTML with headless Chrome (see README).
"""
from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHOTS = "../screenshots"
OUT = ROOT / "report" / "report.html"

STUDENT = "davisdsuess"
DATE = "December 17, 2026"


def esc(s: str) -> str:
    return html.escape(s)


def img(name: str, caption: str) -> str:
    return (f'<figure><img src="{SHOTS}/{name}" alt="{esc(caption)}">'
            f'<figcaption>{esc(caption)}</figcaption></figure>')


def task(text: str) -> str:
    return f'<div class="task">{text}</div>'


def table(head: list[str], rows: list[list[str]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>"


TIGHT = {"1. Reconnaissance", "D. Services", "2. B. Virus & Threat Protection", "2. C. App & Browser Control",
         "2. D. User Account Control Settings", "4. A. Remove unneeded or unwanted applications – steps",
         "4. B. Default Browser", "5. A. Securing Files and Folders", "5. C. Securing Files and Folders – Shared Folders"}


def page(title: str, *parts: str, cls: str = "") -> str:
    if title in TIGHT:
        cls += " tight"
    return f'<section class="page {cls}"><h2>{esc(title)}</h2>{"".join(parts)}</section>'


P: list[str] = []

# ---------------------------------------------------------------- cover / info
P.append("""<section class="page cover">
<div class="kicker">Udacity – Introduction to Cybersecurity – Project 1</div>
<h1>Securing a Business Network</h1>
<p class="sub">Security report for Joe's Auto Body – Windows 11 PC “JoesGaragePC”</p>
</section>""")

P.append(page("Student Information",
    f"<p><b>Student Name:</b> {STUDENT}</p><p><b>Date of completion:</b> {DATE}</p>",
    "<p><b>Environment:</b> Udacity Cloud Lab VM <i>JoesGaragePC</i> (Azure), signed in as "
    "<code>JoesAuto</code>. All screenshots in this report were taken from that VM during "
    "the lab session on December 17, 2026.</p>",
    "<p><b>Approach.</b> Every step is shown twice where it makes sense: once in the Windows "
    "GUI (the way the template asks for it) and once in an elevated PowerShell window, which "
    "gives exact, verifiable values. Changes were made in the order the template recommends; "
    "the firewall was switched on last.</p>"))

P.append(page("Securing a Computer System",
    task("Joe's Auto Body uses one PC for business data. Former employees used it for "
         "non-work activities and Joe suspects that others broke into it and transfer files "
         "over the internet. Goal: secure it according to industry best practices so it can "
         "be used as a standard PC again."),
    "<h3>Summary of findings</h3>",
    table(["Area", "Found (before)", "Done (after)"], [
        ["Firewall", "Off for Domain, Private and Public", "On for all three profiles, inbound blocked by default"],
        ["Accounts", "Unknown accounts <i>Hacker</i> (admin) and <i>Frank</i>; Jane is admin; A User is not", "Hacker and Frank deleted; only JoesAuto and AUser are admins"],
        ["UAC", "Never notify", "Notify me only when apps try to make changes (default)"],
        ["Remote access / file transfer", "RealVNC Server, IIS web server and FTP server running; Remote Assistance allowed", "VNC uninstalled; W3SVC, FTP and VNC services stopped and disabled; Remote Assistance off"],
        ["Applications", "Spotify, VLC, MediaMonkey, Solitaire, Xbox apps, installers in Downloads", "Removed; Chrome set as default browser"],
        ["Password policy", "Min. length 0, no complexity, max. age 42 days, no history, lockout after 10", "8 chars, complexity on, 120 days, 5 remembered, lockout after 5 for 15 min"],
        ["App &amp; browser control", "Potentially unwanted app blocking off", "All reputation-based protection on"],
        ["Files", "Account <i>Hacker</i> had an explicit ACE on JoesWork", "JoesWork limited to Joe and Jane; Business Files shared with Joe and Jane only"],
    ])))

# ---------------------------------------------------------------- 1 Reconnaissance
P.append(page("1. Reconnaissance",
    task("Document the hardware, software, user access, system and security services on the PC."),
    "<p>Reconnaissance was done read-only first. A quick overview from an elevated PowerShell "
    "(accounts, administrators, firewall, Defender, UAC and suspicious services) is shown below; "
    "each item is then documented in the GUI in the following sections.</p>",
    img("05-ps-local-users-admins.png", "Local users and members of the Administrators group (before)"),
    img("06-ps-security-baseline-before.png", "Firewall profiles off, Defender on, UAC prompt behaviour 0 (never notify), FTP/VNC/IIS running")))

P.append(page("A. Hardware",
    task("Fill in the table with system information for Joe's PC (Settings &gt; System &gt; About)."),
    table(["Item", "Value"], [
        ["Device Name", "JoesGaragePC"],
        ["Processor", "Intel(R) Xeon(R) Platinum 8171M CPU @ 2.60GHz, 2.10 GHz"],
        ["Installed RAM", "7.95 GB"],
        ["System Type", "64-bit operating system, x64-based processor"],
        ["Windows Edition", "Windows 11 Pro"],
        ["Version", "23H2"],
        ["Installed on", "5/30/2025"],
        ["OS build", "22631.5335"],
    ]),
    "<p>Storage: 143 GB (29 GB used); no dedicated GPU. The PC is an Azure virtual machine.</p>"))
P.append(page("Screenshot – Hardware Information",
    img("01-about-device.png", "Settings > System > About – device specifications"),
    img("02-about-windows-specs.png", "Settings > System > About – Windows specifications")))

P.append(page("B. Software Inventory",
    task("List at least 5 installed applications on Joe's computer (Settings &gt; Apps &gt; Installed apps)."),
    "<p>40 apps were installed. Applications outside the standard operating system:</p>",
    "<ol><li>7-Zip 24.09 (x64)</li><li>Google Chrome</li><li>RealVNC Server 7.13.1</li>"
    "<li>Spotify</li><li>VLC media player</li><li>MediaMonkey 2024</li>"
    "<li>Solitaire &amp; Casual Games</li><li>Xbox / Xbox Live / Game Assist</li></ol>",
    "<p>The Downloads folder also contained the installers for VNC Server, Spotify, VLC, "
    "MediaMonkey, Chrome and 7-Zip (see screenshot in section D).</p>"))
P.append(page("Screenshot – Software Inventory",
    img("03-installed-apps-1.png", "Installed apps (1/2) – 40 apps found"),
    img("04-installed-apps-2.png", "Installed apps (2/2)")))

P.append(page("C. Accounts",
    task("List the accounts found on Joe's PC and their access level "
         "(Computer Management &gt; Local Users and Groups &gt; Users)."),
    table(["Account Name", "Full Name", "Access Level"], [
        ["AUser", "A User", "Standard user (enabled)"],
        ["DefaultAccount", "–", "Built-in, system-managed (disabled)"],
        ["Frank", "Frank", "Standard user (enabled), not in Joe's list"],
        ["Guest", "–", "Built-in guest (disabled)"],
        ["Hacker", "A Hacker", "<b>Administrator</b> (enabled), not in Joe's list"],
        ["JaneS", "Jane Smith", "<b>Administrator</b> (enabled)"],
        ["JoesAuto", "–", "<b>Administrator</b> – the renamed built-in Administrator account (description “Built-in account for administering…”)"],
        ["NotAdmin", "Do not use", "Standard user (enabled)"],
        ["WDAGUtilityAccount", "–", "Built-in, Defender Application Guard (disabled)"],
    ]),
    "<p>Administrators group members: Hacker, JaneS, JoesAuto. The Remote Desktop Users group was empty.</p>"))
P.append(page("Screenshot – Local Users",
    img("10-local-users-before.png", "Local Users and Groups > Users (before)"),
    img("11-administrators-before.png", "Administrators group properties (before): Hacker, JaneS, JoesAuto")))

P.append(page("D. Services",
    task("Provide a screenshot of the services running on this PC (Search &gt; Services)."),
    img("12-services-overview.png", "Services console"),
    img("13-services-w3svc-running.png", "World Wide Web Publishing Service – Running, Automatic"),
    "<p>Besides the normal Windows services, three services that do not belong on an office PC "
    "were running with startup type <i>Automatic</i>: <b>World Wide Web Publishing Service</b> "
    "(W3SVC, IIS), <b>Microsoft FTP Service</b> (ftpsvc, serving <code>C:\\FTP-Test</code>) and "
    "<b>RealVNC Server</b> (vncserver, remote control).</p>"))
P.append(page("D. Services – evidence (PowerShell)",
    img("50-ps-w3svc-running-wmi.png", "Get-Service and Get-WmiObject Win32_Service for W3SVC"),
    img("07-ps-shares-downloads.png", "Administrative shares, Downloads (installers) and Documents folders")))

P.append(page("E. Security Services",
    task("View a summary of security on Windows 11 (Windows Security). Only report, do not change anything yet."),
    img("14-windows-security-home.png", "Windows Security – Security at a glance (before)"),
    "<p>Firewall &amp; network protection is flagged red (“Firewalls are turned off”), App &amp; "
    "browser control and Device security show warnings.</p>"))
P.append(page("E. Security Services – Windows Firewall & network protection",
    img("15-firewall-network-protection-before.png", "Domain, Private and Public network: Firewall is off")))
P.append(page("E. Security Services – Windows Defender Firewall",
    img("20-defender-firewall-cpl-before.png", "Control Panel > System and Security > Windows Defender Firewall: state Off")))
P.append(page("E. Security Services – Virus protection",
    img("16-virus-threat-protection-before.png", "Virus & threat protection – last scan 6/2/2025"),
    img("17-virus-settings-realtime-on.png", "Real-time, cloud-delivered protection and sample submission are on")))
P.append(page("E. Security Services – User Account Settings",
    img("23-uac-never-notify-before.png", "User Account Control Settings (before)"),
    "<p><b>What is the current setting on the UAC?</b> The slider is at the bottom: "
    "<b>Never notify</b> (apps can install software or change the computer without any prompt). "
    "The registry confirms it: <code>ConsentPromptBehaviorAdmin = 0</code>, "
    "<code>PromptOnSecureDesktop = 0</code>.</p>"))
P.append(page("E. Security Services – Security and Maintenance",
    img("21-security-maintenance-before.png", "Security and Maintenance – “UAC will never notify you”"),
    img("22-change-security-maintenance-settings.png", "Change Security and Maintenance settings – all security messages enabled")))

P.append(page("Status of the PC's security settings",
    task("Document the status of the security settings and how you determined it."),
    table(["Security Feature", "Status"], [
        ["Firewall product and status – Private network", "Microsoft Defender Firewall – <b>Off</b>"],
        ["Firewall product and status – Public network", "Microsoft Defender Firewall – <b>Off</b> (Public is the active profile; Domain also off)"],
        ["Virus protection product and status", "Microsoft Defender Antivirus – <b>On</b> (real-time and cloud protection on, signatures up to date; last quick scan 6/2/2025)"],
        ["User Account Control Setting", "<b>Never notify</b>"],
    ]),
    "<p><b>Process:</b> Windows Security (Firewall &amp; network protection, Virus &amp; threat "
    "protection), Control Panel &gt; Windows Defender Firewall, UAC settings, and cross-checked in "
    "PowerShell with <code>Get-NetFirewallProfile</code>, <code>Get-MpComputerStatus</code> and the "
    "<code>Policies\\System</code> registry key.</p>"))

P.append(page("Reconnaissance Wrap-up",
    task("Explain the vulnerabilities and risks with these settings. What can happen to Joe's PC if they are not changed?"),
    "<ul>"
    "<li><b>Firewall off:</b> every listening service is reachable from the network – IIS (port 80), "
    "FTP (21), VNC (5900) and SMB. An attacker can browse, upload or download files and attack "
    "these services directly; worms can spread to the PC.</li>"
    "<li><b>UAC set to Never notify:</b> any program started by an administrator gets full rights "
    "silently, so malware, drive-by downloads or a malicious installer can change the system, "
    "disable protection or install backdoors without Joe noticing.</li>"
    "<li><b>Unknown administrator account “Hacker”</b> (plus unneeded account “Frank”): an attacker "
    "already has a privileged foothold and can log back in at any time.</li>"
    "<li><b>Remote-control and file-transfer services</b> (RealVNC Server, FTP, IIS) running "
    "automatically: matches Joe's suspicion that files are transferred over the internet – "
    "customer data can leak (confidentiality) or be altered (integrity).</li>"
    "<li><b>Potentially unwanted app blocking off</b> and non-business software (games, media "
    "players) increase the attack surface and the chance of malware.</li>"
    "<li><b>Weak password policy</b> (no minimum length, no complexity) allows easy brute force.</li>"
    "</ul>"))

# ---------------------------------------------------------------- 2 Securing the PC
P.append(page("2. Securing the PC",
    task("Pick at least 3 of the 5 areas: Firewall, Virus &amp; Threat Protection, App &amp; Browser "
         "Control, User Account Control, Securing Removable Media."),
    "<p><b>All five areas were secured</b> (sections 2.A – 2.E). The firewall was switched on "
    "as the very last step, as the template recommends.</p>"))

P.append(page("2. A. Firewall",
    task("Ensure the Windows Firewall is enabled for all network access. Explain the process. What protection does this provide?"),
    "<p><b>Process.</b> Because this PC is a cloud lab that is reached over Remote Desktop, the "
    "built-in <i>Remote Desktop</i> rule group was enabled first so the session would not be cut "
    "off. Then the firewall was turned on for the Domain, Private and Public profiles with inbound "
    "traffic blocked by default and outbound allowed "
    "(<code>Set-NetFirewallProfile -Profile Domain,Private,Public -Enabled True "
    "-DefaultInboundAction Block -DefaultOutboundAction Allow</code>). The same can be done in "
    "Windows Security &gt; Firewall &amp; network protection by clicking <i>Turn on</i> for each "
    "network, or in Control Panel &gt; Windows Defender Firewall &gt; <i>Turn Windows Defender "
    "Firewall on or off</i>.</p>"
    "<p><b>Protection.</b> The firewall blocks unsolicited inbound connections to services on the "
    "PC (web, FTP, VNC, file sharing), so attackers and worms on the network or internet can no "
    "longer reach them. Only explicitly allowed traffic gets in, and Joe is notified when a new app "
    "tries to accept connections.</p>",
    img("38-firewall-network-protection-after.png", "Firewall & network protection – Firewall is on for all networks")))
P.append(page("2. A. Firewall – evidence",
    img("37-firewall-cpl-after.png", "Control Panel – Windows Defender Firewall state On"),
    img("36-ps-firewall-enabled.png", "Get-NetFirewallProfile – all profiles enabled, inbound Block")))

P.append(page("2. B. Virus & Threat Protection",
    task("Ensure Defender antivirus is enabled, updates automatically and continually scans. Include proof that a quick scan was performed."),
    "<p>Real-time protection, cloud-delivered protection and automatic sample submission were "
    "already on (screenshot in section E). Security intelligence was updated with "
    "<code>Update-MpSignature</code> and a quick scan was run on 12/17/2026 at 2:27 PM: "
    "<b>0 threats found, 33,063 files scanned, 35 seconds</b>.</p>",
    img("35-quickscan-gui-after.png", "Virus & threat protection – quick scan 12/17/2026, 0 threats"),
    img("34-ps-quickscan-completed.png", "Get-MpComputerStatus – quick scan start/end time")))

P.append(page("2. C. App & Browser Control",
    task("Enable all reputation-based protection features and provide a screenshot."),
    "<p>Windows Security &gt; App &amp; browser control &gt; Reputation-based protection settings: "
    "<i>Potentially unwanted app blocking</i> was off and has been turned on (block apps and block "
    "downloads). <i>Warn me about password reuse</i> and <i>Warn me about unsafe password storage</i> "
    "were also enabled. Check apps and files, SmartScreen for Edge and for Store apps and phishing "
    "protection are on.</p>",
    img("19-reputation-pua-off-before.png", "Before: potentially unwanted app blocking off"),
    img("31-reputation-after-bottom.png", "After: all protections on")))
P.append(page("2. C. App & Browser Control – after",
    img("30-reputation-after-top.png", "After: check apps and files, SmartScreen for Edge, phishing protection on"),
    img("39-windows-security-home-after.png", "Security at a glance after hardening – firewall and app & browser control green")))

P.append(page("2. D. User Account Control Settings",
    task("Joe wants to be notified whenever apps try to make changes. What is the current setting, what should it be?"),
    "<p><b>Current setting:</b> Never notify. <b>New setting:</b> "
    "<b>Notify me only when apps try to make changes to my computer (default)</b> – Search &gt; "
    "“UAC” &gt; Change User Account Control settings, move the slider one step below the top, OK. "
    "Registry after the change: <code>ConsentPromptBehaviorAdmin = 5</code>, "
    "<code>PromptOnSecureDesktop = 1</code> (prompt on the secure desktop).</p>",
    img("32-uac-default-after.png", "UAC slider after the change"),
    img("65-logon-banner-uac-registry.png", "Registry: UAC values and the new logon banner (see 3.C)")))

P.append(page("2. E. Securing Removable Media",
    task("Deselect “Use AutoPlay for all media and devices” and set Removable Drive to “Ask me every time”."),
    img("24-autoplay-before.png", "AutoPlay before: enabled for all media"),
    img("33-autoplay-after.png", "AutoPlay after: unchecked, Removable drive = Ask me every time (saved; DisableAutoplay = 1)")))

# ---------------------------------------------------------------- 3 Access
P.append(page("3. Securing Access",
    task("Only JoesAuto, Jane Smith, A User, NotAdmin and the built-in Guest, DefaultAccount and "
         "WDAGUtility accounts should exist. Only JoesAuto and A User may be administrators. "
         "Warning banner at logon, no remote access, password and lockout policy."),
    "<p>The rules were implemented as follows (details on the next pages):</p>"
    "<ul><li>Accounts <b>Hacker</b> and <b>Frank</b> deleted.</li>"
    "<li><b>JaneS</b> removed from Administrators, <b>AUser</b> added – Administrators now contains only AUser and JoesAuto.</li>"
    "<li>UAC set to notify (2.D).</li>"
    "<li>Logon warning banner configured (<i>Interactive logon: Message title/text</i>).</li>"
    "<li>Remote access: RealVNC Server removed, Remote Assistance disabled, FTP/IIS disabled, inbound "
    "firewall on. Remote Desktop itself is still enabled only because this lab PC can be reached "
    "exclusively over RDP; on Joe's real PC it is switched off in Settings &gt; System &gt; Remote "
    "Desktop (fDenyTSConnections = 1) and the RDP firewall rule disabled.</li>"
    "<li>Password policy and account lockout policy set (3.C).</li></ul>"))

P.append(page("3. A. User Accounts",
    task("Which accounts should not be there? How did you remove them? Why is it important?"),
    "<ol><li><b>Accounts that should not be there:</b> <b>Hacker</b> (“A Hacker”, member of "
    "Administrators) and <b>Frank</b> (not in Joe's list, probably a former employee).</li>"
    "<li><b>Steps:</b> Computer Management &gt; Local Users and Groups &gt; Users, right-click the "
    "account &gt; Delete (equivalent PowerShell used here: <code>Remove-LocalUser -Name "
    "Frank,Hacker</code>). The Hacker account also had an explicit read permission on the "
    "<i>JoesWork</i> folder, which was removed later (5.A).</li>"
    "<li><b>Why:</b> every unneeded account is an extra way in. Old or unknown accounts are not "
    "monitored, often have weak or known passwords and keep their rights after the person left. "
    "An attacker-created admin account is a persistent backdoor: full control, data theft, "
    "installing malware, covering tracks. Removing them follows the principle of <b>least "
    "privilege</b> and reduces the attack surface.</li></ol>",
    img("40-ps-accounts-after.png", "Remove-LocalUser / group changes and the resulting accounts")))

P.append(page("3. B. Administrator Privilege",
    task("Which accounts have administrator rights that shouldn't? How did you determine this? Three risks of users with admin rights."),
    "<p><b>Accounts:</b> <b>Hacker</b> and <b>JaneS</b> were members of Administrators; by Joe's "
    "rule only JoesAuto and A User may be. A User was <i>not</i> an administrator.</p>"
    "<p><b>How determined:</b> Local Users and Groups &gt; Groups &gt; Administrators &gt; Properties "
    "(and <code>Get-LocalGroupMember Administrators</code>). Fix: Hacker deleted, JaneS removed from "
    "the group (stays a standard user), AUser added.</p>"
    "<p><b>Risks of admin rights:</b></p><ol>"
    "<li>Malware or a phishing attachment runs with full rights and can disable antivirus/firewall or install rootkits.</li>"
    "<li>The user can install unapproved or pirated software, games and remote tools (as happened here).</li>"
    "<li>An admin can read and change every user's files and create new accounts – a stolen admin password compromises the whole PC.</li></ol>",
    img("42-administrators-after.png", "Administrators after the change: AUser, JoesAuto")))
P.append(page("3. B. Administrator Privilege – screenshots",
    img("11-administrators-before.png", "Before: Hacker, JaneS, JoesAuto"),
    img("41-local-users-after.png", "Users after: Frank and Hacker removed")))

P.append(page("3. C. Setting Access and Authentication Policies",
    task("Set the password policy (8 characters, complexity, 120 days, 5 remembered) and lockout "
         "(5 attempts, locked 15 minutes) with Local Security Policy. Explain the process."),
    "<p><b>Process.</b> Search &gt; <i>Local Security Policy</i> (secpol.msc) &gt; Account Policies:</p>"
    "<ul><li><b>Password Policy:</b> Enforce password history = 5, Maximum password age = 120 days, "
    "Minimum password length = 8, Password must meet complexity requirements = Enabled (double-click "
    "the policy, choose the value, OK).</li>"
    "<li><b>Account Lockout Policy:</b> Account lockout threshold = 5 invalid logon attempts, "
    "Account lockout duration = 15 minutes, Reset account lockout counter after = 15 minutes.</li>"
    "<li>The numeric values were set with <code>net accounts /minpwlen:8 /maxpwage:120 /uniquepw:5 "
    "/lockoutthreshold:5 /lockoutduration:15 /lockoutwindow:15</code> and complexity in the GUI; "
    "the GUI shows the result.</li>"
    "<li><b>Auditing and logging:</b> Local Policies &gt; Audit Policy – Audit logon events, Audit "
    "account logon events and Audit account management set to Success and Failure, so failed "
    "logons and account changes appear in the Security event log.</li>"
    "<li><b>Logon banner:</b> Local Policies &gt; Security Options &gt; Interactive logon: Message "
    "title / text – “Joes Auto Body – Authorized Use Only”.</li></ul>"
    "<p>Before the change the policy was: minimum length 0, maximum age 42 days, no history, "
    "lockout after 10 attempts for 10 minutes.</p>"))
P.append(page("3. C. Screenshot of the Local Security Policy window",
    img("44-local-security-policy-window.png", "Local Security Policy with Account Policies and Local Policies expanded"),
    img("48-audit-policy-after.png", "Audit Policy – logon, account logon and account management: Success, Failure")))
P.append(page("3. C. Screenshot of Setting the Password Policy",
    img("45-complexity-enabled-dialog.png", "Password must meet complexity requirements – Enabled"),
    img("46-password-policy-after.png", "Password Policy after the change")))
P.append(page("3. C. Screenshot of Setting the Account Lockout Policy",
    img("47-account-lockout-policy-after.png", "Account Lockout Policy: 5 attempts, 15 minutes"),
    img("43-net-accounts-policy-set.png", "net accounts – resulting policy")))

# ---------------------------------------------------------------- 4 Applications
P.append(page("4. Securing Applications",
    task("Rules: Chrome as default browser; no games or non-work applications; remove hacking "
         "programs; the PC is used for standard office work only (website and supplier file "
         "transfer run elsewhere)."),
    "<p>Analysis and actions on the following pages.</p>"))
P.append(page("4. A. Remove unneeded or unwanted applications",
    "<p><b>Applications that violate the policy:</b></p><ol>"
    "<li><b>RealVNC Server 7.13.1</b> – remote-control server running as a service: a “hacking”/backdoor tool on this PC.</li>"
    "<li><b>Spotify</b>, <b>VLC media player</b>, <b>MediaMonkey 2024</b> – non-work media applications.</li>"
    "<li><b>Solitaire &amp; Casual Games</b>, <b>Xbox</b>, Xbox Live components and <b>Game Assist</b> – games.</li>"
    "<li>Server roles that are not needed because the website and supplier transfers are hosted "
    "elsewhere: IIS web server and FTP server (handled in 4.C).</li></ol>"
    "<p><b>Vulnerabilities, threats and risks of unnecessary applications:</b></p><ol>"
    "<li>More software = more unpatched vulnerabilities an attacker can exploit.</li>"
    "<li>Remote-access and file-transfer tools allow unauthorized access and data exfiltration.</li>"
    "<li>Free media/game apps and their installers are common malware and adware carriers and can violate licensing.</li>"
    "<li>They consume resources and distract from work; their network traffic hides malicious traffic.</li></ol>"
    "<p>A search of the disk for common hacking tools (nmap, Wireshark, mimikatz, netcat, Hydra, …) "
    "found nothing else; the only hits were Defender and Edge components.</p>",
    img("59-ps-hacking-tool-search-ftp-iis-content.png", "Contents of C:\\FTP-Test and wwwroot; tool search (no hacking tools)")))
P.append(page("4. A. Remove unneeded or unwanted applications – steps",
    "<p><b>Steps.</b> Settings &gt; Apps &gt; Installed apps &gt; “…” &gt; Uninstall works for each app. "
    "Here the vendors' uninstallers were run from an elevated PowerShell (silent switches) – VLC "
    "<code>uninstall.exe /S</code>, RealVNC <code>msiexec /x {CB75A32A-…} /qn</code>, MediaMonkey "
    "<code>unins000.exe /VERYSILENT</code>, Spotify <code>Spotify.exe /uninstall /silent</code> – "
    "and the Store games with <code>Get-AppxPackage … | Remove-AppxPackage</code> (only the system "
    "component XboxGameCallableUI cannot be removed). The leftover installers in Downloads and the "
    "desktop shortcuts were deleted. Installed apps went from 40 to 32.</p>",
    img("53-ps-uninstall-strings.png", "Uninstall strings of the unwanted programs"),
    img("54-ps-programs-after-uninstall.png", "Remaining programs and Downloads after cleanup")))
P.append(page("4. A. Installed apps after cleanup",
    img("57-installed-apps-after-1.png", "Installed apps after cleanup (1/2) – 32 apps"),
    img("58-installed-apps-after-2.png", "Installed apps after cleanup (2/2)")))

P.append(page("4. B. Default Browser",
    task("Joe wants all users to use Chrome by default. Explain how to set default applications in Windows 11."),
    "<p>Settings &gt; Apps &gt; Default apps &gt; search “Chrome” &gt; Google Chrome &gt; "
    "<b>Set default</b> (next to “Make Google Chrome your default browser”). Windows then assigns "
    ".htm, .html, HTTP and HTTPS to Chrome. Chrome itself was up to date (version 159.0.8154.60, "
    "updated 12/17/2026). For all users of a managed PC the same can be enforced with the Group Policy "
    "“Set a default associations configuration file”.</p>",
    img("55-default-browser-before.png", "Before: .htm/.html opened with Microsoft Edge"),
    img("56-default-browser-chrome-after.png", "After: Chrome is the default browser")))

P.append(page("4. C. Windows Services",
    task("Confirm whether web services are on, stop them and make sure they do not run after a restart."),
    "<p>Yes – <b>World Wide Web Publishing Service</b> was <i>Running</i> with startup type "
    "<i>Automatic</i> (also the Microsoft FTP Service and RealVNC Server). In Services: double-click "
    "the service &gt; <b>Stop</b> &gt; Startup type <b>Disabled</b> &gt; OK. PowerShell equivalent "
    "used: <code>Stop-Service W3SVC,ftpsvc,vncserver -Force; Set-Service … -StartupType Disabled</code>. "
    "Afterwards http://localhost no longer answers.</p>",
    img("52-services-stopped-disabled-localhost-down.png", "All three services Stopped / Disabled; localhost unreachable")))
P.append(page("4. C. Screenshot of the Services window",
    img("13-services-w3svc-running.png", "Services – World Wide Web Publishing Service running (before)"),
    img("12-services-overview.png", "Services console overview")))
P.append(page("4. C. Web server status",
    task("Get-Service, Get-WmiObject Win32_Service -Filter \"Name='W3SVC'\" and http://localhost."),
    img("50-ps-w3svc-running-wmi.png", "Get-Service / Get-WmiObject – W3SVC Running, StartMode Auto"),
    img("51-iis-localhost-before.png", "http://localhost showed the IIS start page (before)")))

# ---------------------------------------------------------------- 5 Files
P.append(page("5. A. Securing Files and Folders",
    task("Make sure only Joe and Jane can view or change the JoesWork files. Explain the process."),
    "<p><b>Check:</b> right-click <i>JoesWork</i> &gt; Properties &gt; Security (and "
    "<code>icacls</code>). Before: an explicit entry for the <b>Hacker</b> account (Read &amp; "
    "execute) plus inherited Full control for SYSTEM, Administrators and JoesAuto; Jane had no "
    "entry at all.</p>"
    "<p><b>Change:</b> Security &gt; Advanced &gt; Disable inheritance (convert, then remove the "
    "unwanted entries), remove the Hacker entry and Administrators, Add &gt; JaneS with Modify. "
    "Result: <b>JoesAuto – Full control, Jane Smith – Modify, SYSTEM – Full control</b> (needed by "
    "Windows itself, e.g. for backup and indexing). Done here with "
    "<code>icacls JoesWork /reset /T</code> and <code>icacls JoesWork /inheritance:r /grant:r "
    "JoesAuto:(OI)(CI)F JaneS:(OI)(CI)M SYSTEM:(OI)(CI)F</code>; the two files inherit the same "
    "rights.</p>",
    img("08-ps-joeswork-acl-before.png", "Before: Hacker has an explicit ACE on JoesWork"),
    img("60-ps-joeswork-acl-after.png", "After: only SYSTEM, JaneS (Modify), JoesAuto (Full)")))
P.append(page("5. A. JoesWork – Security tab",
    img("61-joeswork-security-tab-after.png", "JoesWork Properties > Security: SYSTEM, Jane Smith, JoesAuto")))

P.append(page("5. B. Securing Files and Folders – Encryption",
    task("Joe wants his work files encrypted with the password given in the template. How would you do it? "
         "Which encryption method? What security fundamentals does this provide?"),
    "<p><b>How:</b> right-click the <i>JoesWork</i> folder &gt; 7-Zip &gt; <i>Add to archive…</i> "
    "&gt; Archive format <b>7z</b>, Encryption method <b>AES-256</b>, tick <b>Encrypt file "
    "names</b>, enter the password twice, OK. Then verify that the archive opens only with the "
    "password and securely delete the unencrypted originals (or keep them only on Joe's "
    "encrypted backup).</p>"
    "<p><b>Recommended method:</b> AES-256 in the 7z format (ZipCrypto is weak and leaks file "
    "names). The password should be shared with Jane out of band, never stored next to the "
    "archive. For the whole disk, BitLocker would additionally protect the data if the PC is "
    "stolen.</p>"
    "<p><b>Security fundamentals:</b> <b>Confidentiality</b> (only someone with the password can "
    "read the customer data, even if the files are copied off the PC) and, through 7-Zip's "
    "integrity check, detection of tampering (<b>integrity</b>).</p>",
    img("67-7zip-aes256-dialog.png", "7-Zip Add to Archive prepared for JoesWork: 7z, AES-256, encrypt file names")))

P.append(page("5. C. Securing Files and Folders – Shared Folders",
    task("Share the “Business Files” folder under Documents with Jane only (only Joe and Jane)."),
    "<p><b>How:</b> right-click <i>Business Files</i> &gt; Properties &gt; Sharing &gt; "
    "<b>Advanced Sharing</b> &gt; Share this folder &gt; Permissions: remove <i>Everyone</i>, add "
    "<b>JaneS</b> (Change + Read) and <b>JoesAuto</b> (Full Control). On the Security tab the NTFS "
    "permissions were limited the same way (inheritance removed; JaneS Modify, JoesAuto and SYSTEM "
    "Full control), because the effective right is the stricter of share and NTFS permission. "
    "Password-protected sharing is on, so only these two accounts can connect to "
    "<code>\\\\JoesGaragePC\\Business Files</code>. (PowerShell used: <code>New-SmbShare -Name "
    "'Business Files' -FullAccess JoesAuto -ChangeAccess JaneS</code>.)</p>",
    img("64-business-files-share-permissions.png", "Share permissions: Jane Smith (Change, Read) and JoesAuto"),
    img("63-business-files-sharing-tab.png", "Business Files is shared as \\\\JoesGaragePC\\Business Files")))
P.append(page("5. C. Shared folder – evidence",
    img("62-ps-business-files-share-acl.png", "NTFS and share ACL of Business Files"),
    "<p><b>Security principle followed (sections 3 and 5):</b> <b>least privilege</b> / need to "
    "know – each person gets only the access required for the job – together with defense in "
    "depth (share permissions + NTFS permissions + firewall + encryption).</p>"))

CSS = """
@page { size: Letter; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: Arial, Helvetica, sans-serif; color: #1d2433; font-size: 10.5pt; line-height: 1.38; }
.page { width: 8.5in; min-height: 11in; padding: 0.55in 0.6in 0.5in; page-break-after: always; position: relative; }
.page:last-child { page-break-after: auto; }
h1 { font-size: 30pt; margin: 0 0 12pt; color: #02b3e4; }
h2 { font-size: 17pt; margin: 0 0 10pt; color: #2e3d49; border-bottom: 3px solid #02b3e4; padding-bottom: 4pt; }
h3 { font-size: 12pt; margin: 10pt 0 6pt; }
.cover { display: flex; flex-direction: column; justify-content: center; background: #2e3d49; color: #fff; }
.cover .kicker { font-size: 12pt; letter-spacing: .04em; text-transform: uppercase; color: #9fe6f8; margin-bottom: 14pt; }
.cover .sub { font-size: 14pt; }
.task { background: #eef7fb; border-left: 4px solid #02b3e4; padding: 6pt 9pt; margin: 0 0 9pt; font-size: 9.5pt; color: #33475b; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 9.5pt; }
th, td { border: 1px solid #c9d3dc; padding: 4pt 6pt; vertical-align: top; text-align: left; }
th { background: #2e3d49; color: #fff; }
tr:nth-child(even) td { background: #f6f8fa; }
figure { margin: 6pt 0 10pt; text-align: center; }
figure img { max-width: 100%; max-height: 4.1in; border: 1px solid #c9d3dc; }
.tight figure img { max-height: 2.75in; }
figcaption { font-size: 8.5pt; color: #5a6b7b; margin-top: 3pt; }
code { font-family: Menlo, Consolas, monospace; font-size: 8.5pt; background: #f1f3f5; padding: 0 2pt; }
ul, ol { margin: 4pt 0 8pt 16pt; padding: 0; }
li { margin-bottom: 3pt; }
"""

OUT.parent.mkdir(exist_ok=True)
OUT.write_text(f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Securing a Business Network – {STUDENT}</title><style>{CSS}</style></head>
<body>{''.join(P)}</body></html>""", encoding="utf-8")
print(f"wrote {OUT} ({len(P)} pages)")
