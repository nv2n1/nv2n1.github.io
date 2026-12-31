---
title: "zzip_dir_open_ext_io(3)"
name: "zzip_dir_open_ext_io"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_dir_open_ext_io/"
description: "zzip_dir_open, zzip_dir_open_ext_io, zzip_dir_read – open zip-archive."
---

<p>zzip_dir_open, zzip_dir_open_ext_io, zzip_dir_read – open zip-archive.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
ZZIP_DIR*
zzip_dir_open(zzip_char_t* filename, zzip_error_t* e)
ZZIP_DIR*
zzip_dir_open_ext_io(zzip_char_t* filename, zzip_error_t* e, zzip_strings_t* ext,
                     zzip_plugin_io_t io)
int
zzip_dir_read(ZZIP_DIR* dir, ZZIP_DIRENT* d)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_dir_open</i> function opens the given zip-archive (if available). The two ext_io arguments will default to use posix io and a set of default fileext that can atleast add .zip ext itself.</p>
<p> <br/> the <i>zzip_dir_open_ext_io</i> function uses explicit ext and io instead of the internal defaults. Setting these to zero is equivalent to <i>zzip_dir_open</i> Note that the referenced ext_io plugin handlers structure must be static as it is not copied to the returned ZZIP_DIR structure.</p>
<p> <br/> fills the dirent-argument with the values and increments the read-pointer of the dir-argument.</p>
<p> <br/> returns 0 if there no entry (anymore).</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;too@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
