---
title: "backup-loaded(1)"
name: "backup-loaded"
section: "1"
letter: "b"
url: "/docs/linux/man/1-backup-loaded/"
description: "backup-loaded – tell the chiark-backup system what to do with a new tape"
---

<p>backup-loaded – tell the chiark-backup system what to do with a new tape</p> <h2>SYNOPSIS</h2>
<pre><code>backup-loaded [TAPEID]</code></pre><h2>DESCRIPTION</h2>
<p>backup-loaded: this tells the scripts that a currently unlabelled tape should be treated as tape X: eg: <br/> <b>backup-loaded b3</b> <br/> will cause it to treat it as tape `b3'. NB: this won't override the TAPEID label written on the tape; it's just for use with previously unused tapes. This applies only to the next time the backup scripts are invoked. You can say just <br/> <b>backup-loaded</b> <br/> to go back to the default behaviour, which is to fail if the tape has no TAPEID.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>TAPEID</b></dt> 
<dd>Treat the tape as label TAPEID</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/chiark-backup/settings.pl</i></dt> 
<dd>Configuration file for the whole of chiark-backup</dd>
</dl> <h2>AUTHOR</h2>
<p>This Manual page was written by Matthew Vernon &lt;matthew@debian.org&gt; but may be used by anyone.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-1998,2000-2001 Ian Jackson &lt;ian@chiark.greenend.org.uk&gt; <br/> Copyright (C) 1999 Peter Maydell &lt;pmaydell@chiark.greenend.org.uk&gt; <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
