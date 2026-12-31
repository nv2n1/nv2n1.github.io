---
title: "zzip_dirhandle(3)"
name: "zzip_dirhandle"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_dirhandle/"
description: "zzip_dirhandle, zzip_dirfd – get handle."
---

<p>zzip_dirhandle, zzip_dirfd – get handle.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
ZZIP_DIR*
zzip_dirhandle(ZZIP_FILE* fp)
int
zzip_dirfd(ZZIP_DIR* dir)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_dirhandle</i> function will just return the fp-&gt;dir value.</p>
<p> <br/> If a ZZIP_FILE is contained within a zip-file that one will be a valid pointer, otherwise a NULL is returned and the ZZIP_FILE wraps a real file.</p>
<p> <br/> The <i>zzip_dirfd</i> function will just return dir-&gt;fd</p>
<p> <br/> If a ZZIP_DIR does point to a zipfile then the file-descriptor of that zipfile is returned, otherwise a NULL is returned and the ZZIP_DIR wraps a real directory DIR (if you have dirent on your system).</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
