# Linux & macOS

[All bookmarks](README.md)

**The machine rebooted overnight. Did everything you rely on come back?**

A green light tells you very little about the backup you expected to run at 2 a.m. I’d check the job history and the last file I could actually recover.

| Resource | What it helps with | Access |
| --- | --- | --- |
| [Ubuntu automatic updates](https://documentation.ubuntu.com/server/how-to/software/automatic-updates/) | Check which updates are eligible, where the logs live and when a reboot might happen. | Free guide, Ubuntu |
| [systemd journal reference](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) | Find the log entries for a service during the previous boot, if the journal retained them. | Free manual, Linux with systemd |
| [Apple Activity Monitor](https://support.apple.com/guide/activity-monitor/welcome/mac) | See which process is using memory, CPU or disk when a Mac slows down. | Free guide, macOS |
| [Apple FileVault](https://support.apple.com/guide/mac-help/protect-data-on-your-mac-with-filevault-mh11785/mac) | Understand the recovery options before turning on disk encryption. | Free guide, macOS |
| [Apple Time Machine](https://support.apple.com/en-us/104984) | Check when the last backup finished and find the instructions for restoring files. | Free guide, macOS |

If you depend on a machine while you’re away, check what starts before anyone signs in. Finding out your backup needs an open desktop session is a lot less painful while you’re still sitting at the desk.
