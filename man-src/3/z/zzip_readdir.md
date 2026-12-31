---
title: "zzip_readdir(3)"
name: "zzip_readdir"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_readdir/"
description: "zzip_readdir – read dir."
---

<p>zzip_readdir – read dir.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
ZZIP_DIRENT*
zzip_readdir(ZZIP_DIR* dir)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_readdir</i> function is the equivalent of a <i><a href="/docs/linux/man/2-readdir/">readdir</a>(2)</i> for a realdir or a zipfile referenced by the ZZIP_DIR returned from <i>zzip_opendir</i>.</p>
<p> <br/> The ZZIP_DIR handle (as returned by <i>zzip_opendir)</i> contains a few more entries than being copied into the ZZIP_DIRENT. The only valid fields in a ZZIP_DIRENT are d_name (the file name), d_compr (compression), d_csize (compressed size), st_size (uncompressed size).</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
