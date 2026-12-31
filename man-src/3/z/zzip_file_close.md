---
title: "zzip_file_close(3)"
name: "zzip_file_close"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_file_close/"
description: "zzip_file_close – end usage."
---

<p>zzip_file_close – end usage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
int
zzip_file_close(ZZIP_FILE* fp)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_file_close</i> function is the direct call of <i>zzip_close(fp)</i>. It will cleanup the inflate-portion of <i>zlib</i> and free the structure given.</p>
<p> <br/> it is called quite from the error-cleanup parts of the various <i>_open</i> functions.</p>
<p> <br/> the .refcount is decreased and if zero the fp-&gt;dir is closed just as well.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;Tomi.Ollila@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
