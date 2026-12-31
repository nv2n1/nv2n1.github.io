---
title: "zzip_fread(3)"
name: "zzip_fread"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_fread/"
description: "zzip_read, zzip_fread – read data."
---

<p>zzip_read, zzip_fread – read data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
zzip_ssize_t
zzip_read(ZZIP_FILE* fp, void* buf, zzip_size_t len)
zzip_size_t
zzip_fread(void* ptr, zzip_size_t size, zzip_size_t nmemb, ZZIP_FILE* file)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_read</i> function will <a href="/docs/linux/man/2-read/">read</a>(2) data from a real/zipped file.</p>
<p> <br/> The <i>zzip_read</i> function is the replacement for <i><a href="/docs/linux/man/2-read/">read</a>(2)</i> will fill the given buffer with bytes from the opened file. It will return the number of bytes read, so if the EOF is encountered you will be prompted with the number of bytes actually read.</p>
<p> <br/> If the file-handle is wrapping a stat'able file then it will actually just perform a normal <i><a href="/docs/linux/man/2-read/">read</a>(2)</i>-call, otherwise <i>zzip_file_read</i> is called to decompress the data stream and any error is mapped to <i><a href="/docs/linux/man/3-errno/">errno</a>(3)</i>.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;Tomi.Ollila@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
