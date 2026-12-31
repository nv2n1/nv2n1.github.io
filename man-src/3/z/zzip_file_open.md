---
title: "zzip_file_open(3)"
name: "zzip_file_open"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_file_open/"
description: "zzip_file_open – start usage."
---

<p>zzip_file_open – start usage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
ZZIP_FILE*
zzip_file_open(ZZIP_DIR* dir, zzip_char_t* name, int o_mode)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_file_open</i> function opens an <i>ZZIP_FILE</i> from an already open <i>ZZIP_DIR</i> handle. Since we have a chance to reuse a cached <i>buf32k</i> and <i>ZZIP_FILE</i> memchunk this is the best choice to unpack multiple files.</p>
<p> <br/> Note: the zlib supports 2..15 bit windowsize, hence we provide a 32k memchunk here... just to be safe.</p>
<p> <br/> On error it returns null and sets errcode in the ZZIP_DIR.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;Tomi.Ollila@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
