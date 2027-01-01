---
title: "__zzip_try_open(3)"
name: "__zzip_try_open"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__zzip_try_open/"
description: "__zzip_try_open – internal."
---

<p>__zzip_try_open – internal.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
int
__zzip_try_open(zzip_char_t* filename, int filemode, zzip_strings_t* ext, zzip_plugin_io_t io)</code></pre><h2>DESCRIPTION</h2><p> The <i>__zzip_try_open</i> function will attach any of the .zip extensions then trying to open it the with <i><a href="/docs/linux/man/2-open/">open</a>(2)</i>. This is a helper function for <i>zzip_dir_open</i>, <i>zzip_opendir</i> and <i>zzip_open</i>.</p>
<p> <br/> The <i>__zzip_try_open</i> function returns a new system file handle or -1 on error. On error the <i>__zzip_try_open</i> function leaves the <a href="/docs/linux/man/3-errno/">errno</a>(3) of the underlying <a href="/docs/linux/man/2-open/">open</a>(2) call on the last file.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;too@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
