---
title: "utmpset(8)"
name: "utmpset"
section: "8"
letter: "u"
url: "/docs/linux/man/8-utmpset/"
description: "utmpset – logout a line from utmp and wtmp file"
---

<p>utmpset – logout a line from utmp and wtmp file</p> <h2>SYNOPSIS</h2>
<pre><code>utmpset [ -w ] line</code></pre><h2>DESCRIPTION</h2>
<p>The <b>utmpset</b> program modifies the user accounting database <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5) and optionally <b><a href="/docs/linux/man/5-wtmp/">wtmp</a></b>(5) to indicate that the user on the terminal <i>line</i> has logged out.</p>
<p>Ordinary <b><a href="/docs/linux/man/8-init/">init</a></b>(8) processes handle utmp file records for local login accounting. The <b>runit</b>(8) program doesn't include code to update the utmp file, the <b><a href="/docs/linux/man/8-getty/">getty</a></b>(8) processes are handled the same as all other services.</p>
<p>To enable local login accounting, add <b>utmpset</b> to the <b><a href="/docs/linux/man/8-getty/">getty</a></b>(8) <i>finish</i> scripts, e.g.:</p>
<p> <br/> $ cat /service/getty-5/finish <br/> #!/bin/sh <br/> exec utmpset -w tty5 <br/> $</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b></dt> 
<dd>wtmp. Additionally to the utmp file, write an empty record for <i>line</i> to the wtmp file.</dd>
</dl> <h2>EXIT CODES</h2>
<p><b>utmpset</b> returns 111 on error, 1 on wrong usage, 0 in all other cases.</p> <h2>SEE ALSO</h2>
<p>sv(8), runsv(8), runit(8), runit-init(8) runsvdir(8), runsvchdir(8), chpst(8), svlogd(8), <a href="/docs/linux/man/8-getty/">getty</a>(8)</p>
<p>https://smarden.org/runit/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
