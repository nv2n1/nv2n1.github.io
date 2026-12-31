---
title: "zzip_dir_alloc_ext_io(3)"
name: "zzip_dir_alloc_ext_io"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_dir_alloc_ext_io/"
description: "zzip_dir_alloc_ext_io, zzip_dir_alloc – start usage."
---

<p>zzip_dir_alloc_ext_io, zzip_dir_alloc – start usage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
ZZIP_DIR*
zzip_dir_alloc_ext_io(zzip_strings_t* ext, const zzip_plugin_io_t io)
ZZIP_DIR*
zzip_dir_alloc(zzip_strings_t* fileext)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_dir_alloc_ext_io</i> function allocates a new ZZIP_DIR handle and do basic initializations before usage by <i>zzip_dir_fdopen</i> <i>zzip_dir_open</i> <i>zzip_file_open</i> or through <i>zzip_open</i> (ext==null flags uses { &quot;.zip&quot; , &quot;.ZIP&quot; } ) (io ==null flags use of posix io defaults)</p>
<p> <br/> The <i>zzip_dir_alloc</i> function is obsolete - it was generally used for implementation and exported to let other code build on it. It is now advised to use <i>zzip_dir_alloc_ext_io</i> now on explicitly, just set that second argument to zero to achieve the same functionality as the old style.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;too@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>

 <h2>SEE ALSO</h2><p> zzip_dir_free</p>
