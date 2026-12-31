---
title: "zzip_opendir_ext_io(3)"
name: "zzip_opendir_ext_io"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_opendir_ext_io/"
description: "zzip_opendir, zzip_opendir_ext_io – start usage."
---

<p>zzip_opendir, zzip_opendir_ext_io – start usage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
ZZIP_DIR*
zzip_opendir(zzip_char_t* filename)
ZZIP_DIR*
zzip_opendir_ext_io(zzip_char_t* filename, int o_modes, zzip_strings_t* ext, zzip_plugin_io_t io)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_opendir</i> function is the equivalent of <i><a href="/docs/linux/man/3-opendir/">opendir</a>(3)</i> for a realdir or zipfile.</p>
<p> <br/> The <i>zzip_opendir</i> function has some magic - if the given argument-path is a directory, it will wrap a real <i><a href="/docs/linux/man/3-opendir/">opendir</a>(3)</i> into the ZZIP_DIR structure. Otherwise it will divert to <i>zzip_dir_open</i> which can also attach a &quot;.zip&quot; extension if needed to find the archive.</p>
<p> <br/> the error-code is mapped to <i><a href="/docs/linux/man/3-errno/">errno</a>(3)</i>.</p>
<p> <br/> The <i>zzip_opendir_ext_io</i> function uses explicit ext and io instead of the internal defaults, setting them to zero is equivalent to <i>zzip_opendir</i></p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
