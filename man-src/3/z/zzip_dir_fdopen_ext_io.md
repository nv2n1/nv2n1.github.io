---
title: "zzip_dir_fdopen_ext_io(3)"
name: "zzip_dir_fdopen_ext_io"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_dir_fdopen_ext_io/"
description: "zzip_dir_fdopen, zzip_dir_fdopen_ext_io – fd reopen."
---

<p>zzip_dir_fdopen, zzip_dir_fdopen_ext_io – fd reopen.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
ZZIP_DIR*
zzip_dir_fdopen(int fd, zzip_error_t* errcode_p)
ZZIP_DIR*
zzip_dir_fdopen_ext_io(int fd, zzip_error_t* errcode_p, zzip_strings_t* ext,
                       const zzip_plugin_io_t io)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_dir_fdopen</i> function is used by the <i>zzip_dir_open</i> and zzip_opendir(2) call. Opens the zip-archive as specified with the fd which points to an already openend file. The <i>zzip_dir_fdopen</i> function then search and parse the zip's central directory.</p>
<p> <br/> NOTE: refcount is zero, so an _open/_close pair will also delete this _dirhandle</p>
<p> <br/> the <i>zzip_dir_fdopen_ext_io</i> function uses explicit ext and io instead of the internal defaults, setting these to zero is equivalent to <i>zzip_dir_fdopen</i></p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;too@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
