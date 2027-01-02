---
title: "backup-checkallused(1)"
name: "backup-checkallused"
section: "1"
letter: "b"
url: "/docs/linux/man/1-backup-checkallused/"
description: "backup-checkallused – check chiark-backup configuration"
---

<p>backup-checkallused – check chiark-backup configuration</p> <h2>SYNOPSIS</h2>
<pre><code>backup-checkallused</code></pre><h2>DESCRIPTION</h2>
<p>`backup-checkallused' does a check of the configuration files. It should give a cryptic summary of the configuration and print 'configuration ok'. If not, fix your config files :-&gt; You have to create the file <br/> /var/lib/chiark-backup/last-tape containing the id of a tape; this helps backup-checkallused know where to start iterating over tapes. Any tapeid will do. (But don't make it the same as the one you want to back up to first.)</p> <h2>OPTIONS</h2>
<p>None</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/chiark-backup/settings.pl</i></dt> 
<dd>Configuration file for the whole of chiark-backup</dd>
</dl> <h2>AUTHOR</h2>
<p>This Manual page was written by Matthew Vernon &lt;matthew@debian.org&gt; but may be used by anyone.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-1998,2000-2001 Ian Jackson &lt;ian@chiark.greenend.org.uk&gt; <br/> Copyright (C) 1999 Peter Maydell &lt;pmaydell@chiark.greenend.org.uk&gt; <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
