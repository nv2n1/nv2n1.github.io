---
title: "zzip_file_read(3)"
name: "zzip_file_read"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_file_read/"
description: "zzip_file_read – read data."
---

<p>zzip_file_read – read data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
zzip_ssize_t
zzip_file_read(ZZIP_FILE* fp, void* buf, zzip_size_t len)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_file_read</i> function reads data from zip-contained file.</p>
<p> <br/> This fuction works like <i><a href="/docs/linux/man/2-read/">read</a>(2)</i> and will fill the given buffer with bytes from the opened file. It will return the number of bytes read, so if the <i>EOF</i> is encountered you will be prompted with the number of bytes actually read.</p>
<p> <br/> This is the routines that needs the <i>buf32k</i> buffer, and it would have need for much more polishing but it does already work quite well.</p>
<p> <br/> Note: the 32K buffer is rather big. The original inflate-algorithm required just that but the latest zlib would work just fine with a smaller buffer.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;Tomi.Ollila@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
