---
title: "zzip_inflate_init(3)"
name: "zzip_inflate_init"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_inflate_init/"
description: "zzip_inflate_init – internal."
---

<p>zzip_inflate_init – internal.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
static int
zzip_inflate_init(ZZIP_FILE* fp, struct zzip_dir_hdr* hdr)</code></pre><h2>DESCRIPTION</h2><p> call <i>inflateInit</i> and setup fp's iterator variables, used by lowlevel <i>_open</i> functions.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;Tomi.Ollila@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
