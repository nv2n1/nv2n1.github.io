---
title: "zzip_tell32(3)"
name: "zzip_tell32"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_tell32/"
description: "zzip_tell, zzip_tell32 – tell."
---

<p>zzip_tell, zzip_tell32 – tell.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
zzip_off_t
zzip_tell(ZZIP_FILE* fp)
long
zzip_tell32(ZZIP_FILE* fp)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_tell</i> function will <i>tell(2)</i> the current position in a real/zipped file</p>
<p> <br/> It will return the current offset within the real/zipped file, measured in uncompressed bytes for the zipped-file case.</p>
<p> <br/> If the file-handle is wrapping a stat'able file then it will actually just perform a normal <i>tell(2)</i>-call, otherwise the offset is calculated from the amount of data left and the total uncompressed size;</p>
<p> <br/> The <i>zzip_tell32</i> function is provided for users who can not use any largefile-mode.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;Tomi.Ollila@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
