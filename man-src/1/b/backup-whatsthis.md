---
title: "backup-whatsthis(1)"
name: "backup-whatsthis"
section: "1"
letter: "b"
url: "/docs/linux/man/1-backup-whatsthis/"
description: "backup-whatsthis – read an id off a tape and display it"
---

<p>backup-whatsthis – read an id off a tape and display it</p> <h2>SYNOPSIS</h2>
<pre><code>backup-whatsthis [--list [n]]</code></pre><h2>DESCRIPTION</h2>
<p>`backup-whatsthis' is a simple script to display the TAPEID of the current tape and optionally list its contents. This script is a bit of a hack and may not be fully reliable.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--list</b></dt> 
<dd>[<i>n</i>] Print TAPEID then list archive n (default 0). Note that archives are numbered from zero.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/chiark-backup/settings.pl</i></dt> 
<dd>Configuration file for the whole of chiark-backup</dd>
</dl> <h2>BUGS</h2>
<p>`backup-whatsthis' is currently hardwired to assume `cpio' type backups when listing; it could be trivially hardwired to assume `zafio' or with slightly more effort it could be done properly :-&gt;.</p> <h2>AUTHOR</h2>
<p>This Manual page was written by Matthew Vernon &lt;matthew@debian.org&gt; but may be used by anyone.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-1998,2000-2001 Ian Jackson &lt;ian@chiark.greenend.org.uk&gt; <br/> Copyright (C) 1999 Peter Maydell &lt;pmaydell@chiark.greenend.org.uk&gt; <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
