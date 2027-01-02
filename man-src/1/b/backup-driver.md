---
title: "backup-driver(1)"
name: "backup-driver"
section: "1"
letter: "b"
url: "/docs/linux/man/1-backup-driver/"
description: "backup-driver – entry point for cron or inittab to start backups"
---

<p>backup-driver – entry point for cron or inittab to start backups</p> <h2>SYNOPSIS</h2>
<pre><code>backup-driver [-test]</code></pre><h2>DESCRIPTION</h2>
<p>`backup-driver' is the script to actually run to do a backup. It assumes that it is being run from cron or inittab unless passed the `test' option</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-test</b></dt> 
<dd>Do not attempt to use backup-bringup to change runlevel. Use this argument when running backup-driver from the command line.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/chiark-backup/settings.pl</i></dt> 
<dd>Configuration file for the whole of chiark-backup</dd>
</dl> <h2>AUTHOR</h2>
<p>This Manual page was written by Matthew Vernon &lt;matthew@debian.org&gt; but may be used by anyone.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-1998,2000-2001 Ian Jackson &lt;ian@chiark.greenend.org.uk&gt; <br/> Copyright (C) 1999 Peter Maydell &lt;pmaydell@chiark.greenend.org.uk&gt; <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
