---

title: "backintime(1)"
name: "backintime"
section: "1"
letter: "b"
url: "/docs/linux/man/1-backintime/"
description: "backintime – Create and manage incremental backups using rsync"
---

<p>backintime – Create and manage incremental backups using rsync</p> <h2>SYNOPSIS</h2>
<p>backintime [&lt;global args&gt;] &lt;commands&gt; [&lt;args&gt;]</p><p>backintime [-h | --help] [-p | --profile NAME|ID] [--config PATH] [--quiet] [--debug] [-v | --version] [--license] [--diagnostics] &lt;commands&gt; [&lt;args&gt;]</p><p>backintime [-h | --help] [-p | --profile NAME|ID] [--config PATH] [--quiet] [--debug] [-v | --version] [--license] [--diagnostics] { backup [--checksum] [--background] | show [--path] [--last] | restore [--checksum] [--delete] [--local-backup | --no-local-backup] [--only-new] [WHAT] [WHERE] [BACKUP_ID] | remove [--skip-confirmation] [BACKUP_ID ...] | prune | unmount | shutdown | check-config [--no-crontab] | pw-cache [{start,stop,restart,reload,status}] }</p><h2>DESCRIPTION</h2>
<p><b>Back In Time</b> is a simple backup tool for Linux. The backup is done by taking backups of a specified set of directories and files. This is the command line tool. The graphical tool is <b>backintime-qt</b>(1).</p> <h3>Incremental or full?</h3>
<p>The backups are incremental and full at the same time. Modified files are transferred, while unchanged files are linked to the new destination using the hard link feature of <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1). This saves storage space. In other words each backup is technically a full backup (contains each file) but copies only the really changed files (to save disk space) and &quot;reuses&quot; unchanged files by setting a so-called &quot;hard-link&quot;.</p> <h3>Scheduling</h3>
<p>For automatic and scheduled backups <b>cron</b>(1) is used.</p> <h3>Restoring</h3>
<p>Restoring is straightforward via file manager, command line or <b>Back In Time</b> itself.</p> <h3>Modes</h3>
<p>Several backup profile modes are supported. The simplest is the <b>Local</b> profile, which creates backups of items on the local machine and stores them on the same machine. Additionally, <b>Local Encrypted</b> profiles encrypt the backups using EncFS. To store backups on a remote machine, the <b>SSH</b> profile can be used. These backups can also be encrypted using the <b>SSH Encrypted</b> profile.</p>
<p>Regarding <b>encrypted</b> profiles, please take a look at <i>A NOTE ON SECURITY</i>.</p> <h2>GLOBAL OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display a short help.</p>
<p><b>-p</b>, <b>--profile NAME|ID</b></p>
<p>Select profile by name or ID.</p>
<p><b>--config PATH</b></p>
<p>Read config from PATH. (Default: $XDG_CONFIG_HOME/backintime/config)</p>
<p><b>--quiet</b></p>
<p>Suppress status messages on standard output.</p>
<p><b>--debug</b></p>
<p>Show debug messages.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show version.</p>
<p><b>--license</b></p>
<p>Show license.</p>
<p><b>--diagnostics</b></p>
<p>Show diagnostic information to support debugging.</p> <h2>COMMANDS</h2> <h3>backup</h3>
<p>Create a new backup, but only if the profile is scheduled and if the machine is not running on battery.</p>
<p><b>--checksum</b></p>
<p>Force to use checksum for checking if files have been changed.</p>
<p><b>--background</b></p>
<p>Run in background via daemonization.</p> <h3>show</h3>
<p>List backup ID’s or paths.</p>
<p><b>--path</b></p>
<p>List backup paths instead of their ID.</p>
<p><b>--last</b></p>
<p>Show the last (youngest) backup only.</p> <h3>restore</h3>
<p>Restores entire backups or selected files and folders from them.</p>
<p><b>--checksum</b></p>
<p>Force to use checksum for checking if files have been changed.</p>
<p><b>--delete</b></p>
<p>Restore and delete newer files which are not in the backup. WARNING: deleting files in filesystem root could break your whole system!!!</p>
<p><b>--local-backup</b></p>
<p>Create backup files before changing local files.</p>
<p><b>--no-local-backup</b></p>
<p>Temporarily disable creation of backup files before changing local files.</p>
<p><b>--only-new</b></p>
<p>Only restore files which do not exist or are newer than those in destination. Using &quot;rsync --update&quot; option.</p>
<p><b>WHAT</b></p>
<p>Restore file or directory WHAT.</p>
<p><b>WHERE</b></p>
<p>Restore to WHERE; empty argument will default to original destination.</p>
<p><b>BACKUP_ID</b></p>
<p>Specific ID or an integer as index (0=last backup; -1=very first backup).</p> <h3>remove</h3>
<p>Remove a backup.</p>
<p><b>--skip-confirmation</b></p>
<p>Skip the confirmation question. Be careful!</p>
<p><b>BACKUP_ID</b></p>
<p>ID of the backup to be removed.</p> <h3>prune</h3>
<p>Remove and keep backups based on &quot;Remove &amp; Retention&quot; policy.</p> <h3>unmount</h3>
<p>Unmount the profile.</p> <h3>shutdown</h3>
<p>Shut down the computer after the backup is finished.</p> <h3>check-config</h3>
<p>Checks the configuration of all profiles. The config file is verified, the backup destination path is created for each profile, and crontab entries are setup for scheduled profiles.</p>
<p><b>--no-crontab</b></p>
<p>Do not install crontab entries.</p> <h3>pw-cache</h3>
<p>Control the Password Cache for non-interactive cronjobs.</p>
<p><b>[start|stop|restart|reload|status]</b></p>
<p>Commands can be send to the daemon.</p> <h2>A NOTE ON SECURITY AND ENCFS</h2>
<p>Because of security issues with EncFS it is planned to remove it from <b>Back In</b> <b>Time</b>. To continue the support of encrypted backups it is the goal to replace it with an alternative if possible. See this document for details and the current state of the transition process.</p>
 <pre>https://github.com/bit-team/backintime/doc/ENCRYPT_TRANSITION.md</pre> <p>The security issues are mentioned in a security audit from 2014 and not fixed until today. The EnCFS project is not maintained anymore and his former maintainer recommend to switch to GoCryptFS. See the following links for further readings:</p>

<p>•EncFS Security Audit (updated blog post): <i></i> &lt;https://defuse.ca/audits/encfs.htm&gt;</p>

<p>•EncFS Security Audit (original mailing list entry): <i></i> &lt;https://sourceforge.net/p/encfs/mailman/message/31849549&gt;</p>

<p>•Back In Time Issue #1734 about transition of the encryption feature: <i></i> &lt;https://github.com/bit-team/backintime/issues/1734&gt;</p> <h2>SEE ALSO</h2>
<p><b>backintime-qt</b>(1), <b>backintime-config</b>(5), <b>backintime-askpass</b>(1)</p>
<p><b>Back In Time</b> project website: <i></i> &lt;https://github.com/bit-team/backintime&gt;</p>
<p><b>Back In Time</b> mailing list: <i></i> &lt;https://mail.python.org/mailman3/lists/bit-dev.python.org&gt;</p> <h2>AUTHOR</h2>
<p><b>Back In Time</b> Team</p>
