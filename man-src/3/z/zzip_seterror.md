---
title: "zzip_seterror(3)"
name: "zzip_seterror"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_seterror/"
description: "zzip_error, zzip_seterror – get errror status."
---

<p>zzip_error, zzip_seterror – get errror status.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
int
zzip_error(ZZIP_DIR* dir)
void
zzip_seterror(ZZIP_DIR* dir, int errcode)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_error</i> function just returns dir-&gt;errcode of the ZZIP_DIR handle see: <i>zzip_dir_open</i>, <i>zzip_dir_open</i>, <i>zzip_readdir</i>, <i>zzip_dir_read</i></p>
<p> <br/> The <i>zzip_seterror</i> function just does dir-&gt;errcode = errcode</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
