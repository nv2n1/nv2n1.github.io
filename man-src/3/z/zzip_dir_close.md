---
title: "zzip_dir_close(3)"
name: "zzip_dir_close"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_dir_close/"
description: "zzip_dir_free, zzip_dir_close –"
---

<p>zzip_dir_free, zzip_dir_close –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
int
zzip_dir_free(ZZIP_DIR* dir)
int
zzip_dir_close(ZZIP_DIR* dir)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_dir_free</i> function will free the zzip_dir handle unless there are still zzip_files attached (that may use its cache buffer). This is the inverse of <i>zzip_dir_alloc</i> , and both are helper functions used implicitly in other zzipcalls e.g. <i>zzip_dir_close</i> = zzip_close</p>
<p> <br/> returns zero on success returns the refcount when files are attached.</p>
<p> <br/> It will also <i>free(2)</i> the <i>ZZIP_DIR-handle</i> given. the counterpart for <i>zzip_dir_open</i> see also <i>zzip_dir_free</i></p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;too@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>

 <h2>SEE ALSO</h2><p> zzip_dir_alloc_ext_io</p>
