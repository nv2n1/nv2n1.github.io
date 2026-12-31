---
title: "zzip_fclose(3)"
name: "zzip_fclose"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_fclose/"
description: "zzip_fclose, zzip_close – end usage."
---

<p>zzip_fclose, zzip_close – end usage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
int
zzip_fclose(ZZIP_FILE* fp)
int
zzip_close(ZZIP_FILE* fp)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_fclose</i> function closes the given ZZIP_FILE handle.</p>
<p> <br/> If the ZZIP_FILE wraps a normal stat'fd then it is just that int'fd that is being closed and the otherwise empty ZZIP_FILE gets freed.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;Tomi.Ollila@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
