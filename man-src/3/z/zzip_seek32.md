---
title: "zzip_seek32(3)"
name: "zzip_seek32"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_seek32/"
description: "zzip_seek, zzip_seek32 – seek."
---

<p>zzip_seek, zzip_seek32 – seek.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
zzip_off_t
zzip_seek(ZZIP_FILE* fp, zzip_off_t offset, int whence)
long
zzip_seek32(ZZIP_FILE* fp, long offset, int whence)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_seek</i> function will perform a <i><a href="/docs/linux/man/2-lseek/">lseek</a>(2)</i> operation on a real/zipped file</p>
<p> <br/> It will try to seek to the offset specified by offset, relative to whence, which is one of SEEK_SET, SEEK_CUR or SEEK_END.</p>
<p> <br/> If the file-handle is wrapping a stat'able file then it will actually just perform a normal <i><a href="/docs/linux/man/2-lseek/">lseek</a>(2)</i>-call. Otherwise the relative offset is calculated, negative offsets are transformed into positive ones by rewinding the file, and then data is read until the offset is reached. This can make the function terribly slow, but this is how gzio implements it, so I'm not sure there is a better way without using the internals of the algorithm.</p>
<p> <br/> The <i>zzip_seek32</i> function is provided for users who can not use any largefile-mode.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;Tomi.Ollila@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
