---
title: "luckybackup(8)"
name: "luckybackup"
section: "8"
letter: "l"
url: "/docs/linux/man/8-luckybackup/"
description: "luckybackup – a powerful, fast and reliable backup & sync tool"
---

<p><b>luckybackup</b> - a powerful, fast and reliable backup &amp; sync tool</p> <h2>SYNOPSIS</h2>
<pre><code>luckybackup [OPTIONS]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p><b>luckybackup</b> is an application that backs-up and/or synchronizes any directories with the power of rsync</p> <h2>OPTIONS</h2>
<p><b> --help</b> <br/> displays this help message <br/> <b> --version</b> <br/> displays the current version of the application <br/> <b> --skip-critical</b> <br/> does not execute tasks that appear with a 'CRITICAL' warning message <br/> <b> --dry-run</b> <br/> executes luckybackup in dry-run (simulation) mode <br/> <b> --silent</b> <br/> executes luckybackup in silent mode (just tray notification icon shown) <br/> <b> -c</b> <br/> console mode. Use this, if there is no graphical environment available <br/> <b> --no-questions</b> <br/> skips confirmation questions asked to user. Implies -c (console mode)</p>

<p><b> [FILE]</b> <br/> is the filename of the already created profile that is going to be executed</p>
<p> <br/> <b> examples</b> <br/> 1. Execute luckybackup gui : <br/> $ luckybackup <br/> 2. Execute luckybackup in silent mode for profile '~/.luckyBackup/profiles/BackupHome.profile' : <br/> $ luckybackup --silent ~/.luckyBackup/profiles/BackupHome.profile</p>
<p>3. Execute luckybackup in console mode for profile '~/.luckyBackup/profiles/BackupHome.profile' : <br/> $ luckybackup -c BackupHome.profile <br/> 4. Execute luckybackup in console mode for profile '~/.luckyBackup/profiles/BackupHome.profile' <br/> Do not ask any questions and skip all operations that appear CRITICAL after the checks : <br/> $ luckybackup --skip-critical --no-questions ~/.luckyBackup/profiles/BackupHome.profile</p>

 <h2>SEE ALSO</h2>
<p>For a complete documentation, please have a look at the application manual via the gui main window help menu.</p> <h2>AUTHOR</h2>
<p>luckybackup was written by &lt;Loukas Avgeriou&gt;.</p>
<p>This manual page was written by luckyb &lt;luckyb69@users.sourceforge.net&gt;, for the Debian project (but may be used by others).</p>
