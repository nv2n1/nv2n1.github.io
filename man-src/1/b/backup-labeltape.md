---
title: "backup-labeltape(1)"
name: "backup-labeltape"
section: "1"
letter: "b"
url: "/docs/linux/man/1-backup-labeltape/"
description: "backup-labeltape – display or change tape label"
---

<p>backup-labeltape – display or change tape label</p> <h2>SYNOPSIS</h2>
<pre><code>backup-labeltape [-force] TAPEID</code></pre><h2>DESCRIPTION</h2>
<p>`backup-labeltape' will display the tape label; it will also label the tape with TAPEID unless the tape already has a label (the -force option will over-write the current label) `test' option</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-force</b></dt> 
<dd>Over-write an existing tape label</dd> 
<dt><b>TAPEID</b></dt> 
<dd>The new label to write to the tape</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/chiark-backup/settings.pl</i></dt> 
<dd>Configuration file for the whole of chiark-backup</dd>
</dl> <h2>AUTHOR</h2>
<p>This Manual page was written by Matthew Vernon &lt;matthew@debian.org&gt; but may be used by anyone.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-1998,2000-2001 Ian Jackson &lt;ian@chiark.greenend.org.uk&gt; <br/> Copyright (C) 1999 Peter Maydell &lt;pmaydell@chiark.greenend.org.uk&gt; <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
