---
title: "zzip_strerror_of(3)"
name: "zzip_strerror_of"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_strerror_of/"
description: "zzip_strerror, zzip_strerror_of – ..."
---

<p>zzip_strerror, zzip_strerror_of – ...</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
zzip_char_t*
zzip_strerror(int errcode)
zzip_char_t*
zzip_strerror_of(ZZIP_DIR* dir)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_strerror_of</i> function fetches the errorcode from the <i>DIR-handle</i> and runs it through <i>zzip_strerror</i> to obtain the static string describing the error.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;Tomi.Ollila@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
