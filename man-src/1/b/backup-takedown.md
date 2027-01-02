---
title: "backup-takedown(1)"
name: "backup-takedown"
section: "1"
letter: "b"
url: "/docs/linux/man/1-backup-takedown/"
description: "backup-takedown – Bring some system services down for backups"
---

<p>backup-takedown – Bring some system services down for backups</p> <h2>SYNOPSIS</h2>
<pre><code>backup-takedown [freq]</code></pre><h2>DESCRIPTION</h2>
<p>`backup-takedown' is for running a reduced level of system services during backups. To use this command you need to configure init by setting up runlevel 5 to provide the level of services you want, and to run backup-driver automatically on entering runlevel 5.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>freq</b></dt> 
<dd>`freq' may be `now', `soon' or nothing depending on the number of warning messages desired - these correspond to warnings.* files.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/chiark-backup/warnings.*</i></dt> 
<dd>Files specifying what number and frequency of warnings will be produced.</dd> 
<dt><i>/etc/chiark-backup/settings.pl</i></dt> 
<dd>Configuration file for the whole of chiark-backup</dd>
</dl> <h2>AUTHOR</h2>
<p>This Manual page was written by Matthew Vernon &lt;matthew@debian.org&gt; but may be used by anyone.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-1998,2000-2001 Ian Jackson &lt;ian@chiark.greenend.org.uk&gt; <br/> Copyright (C) 1999 Peter Maydell &lt;pmaydell@chiark.greenend.org.uk&gt; <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
