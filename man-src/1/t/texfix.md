---
title: "texfix(1)"
name: "texfix"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texfix/"
description: "texfix – fix (or escape) a bug of ROM in some printer."
---

<p>texfix – fix (or escape) a bug of ROM in some printer.</p> <h2>SYNOPSIS</h2>
<pre><code>texfix</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>texfix</b> command. This manual page was written for the Debian GNU/Linux distribution because the original command hadn't manual page. <br/> With some printer, dvi2ps could fail to run with an error message like:</p>
<p>papif: Starting job for kazama@square at Thu Mar 26 15:04:04 1992 on printer NTX-J[M5-112B]:LaserWriter@* <br/> Fatal system error @ 0X400f2fc0 <br/> papif: Finished job at Thu Mar 26 15:04:41 1992</p>
<p>This is because there is a bug of old ROM in some printer. To fix (or escape) this bug, texfix might be useful.</p> <h2>EXAMPLES</h2>
<p>dvi2ps foo.dvi | texfix | lpr</p> <h2>SEE ALSO</h2>
<p>dvi2ps(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Atsuhito Kohda &lt;kohda@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
