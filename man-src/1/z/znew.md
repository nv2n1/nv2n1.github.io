---

title: "znew(1)"
name: "znew"
section: "1"
letter: "z"
url: "/docs/linux/man/1-znew/"
description: "znew – recompress .Z files to .gz files"
---

<p>znew – recompress .Z files to .gz files</p> <h2>SYNOPSIS</h2>
<pre><code>znew [ -ftv9PK] [ name.Z ... ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Znew</b> command recompresses files from .Z (compress) format to .gz (gzip) format. If you want to recompress a file already in gzip format, rename the file to force a .Z extension then apply znew.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Force recompression from .Z to .gz format even if a .gz file already exists.</dd> 
<dt><b>-t</b></dt> 
<dd>Tests the new files before deleting originals.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose. Display the name and percentage reduction for each file compressed.</dd> 
<dt><b>-9</b></dt> 
<dd>Use the slowest compression method (optimal compression).</dd> 
<dt><b>-P</b></dt> 
<dd>Use pipes for the conversion to reduce disk space usage.</dd> 
<dt><b>-K</b></dt> 
<dd>Keep a .Z file when it is smaller than the .gz file; implies <b>-t</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-zmore/">zmore</a></b>(1), <b><a href="/docs/linux/man/1-zdiff/">zdiff</a></b>(1), <b><a href="/docs/linux/man/1-zgrep/">zgrep</a></b>(1), <b><a href="/docs/linux/man/1-zforce/">zforce</a></b>(1), <b><a href="/docs/linux/man/1-gzexe/">gzexe</a></b>(1), <b><a href="/docs/linux/man/1-compress/">compress</a>(1)</b></p> <h2>BUGS</h2>
<p>If the <b>-P</b> option is used, <b>znew</b> does not maintain the timestamp if <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1) does not support the <b>-r</b> option, and does not maintain permissions if <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1) does not support the <b>--reference</b> option.</p>
