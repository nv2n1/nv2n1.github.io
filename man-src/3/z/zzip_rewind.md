---
title: "zzip_rewind(3)"
name: "zzip_rewind"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_rewind/"
description: "zzip_rewind – rewind."
---

<p>zzip_rewind – rewind.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
int
zzip_rewind(ZZIP_FILE* fp)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_rewind</i> function will rewind a real/zipped file.</p>
<p> <br/> It seeks to the beginning of this file's data in the zip, or the beginning of the file for a stat'fd.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;Tomi.Ollila@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
