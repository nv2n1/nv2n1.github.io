---
title: "zzip_closedir(3)"
name: "zzip_closedir"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_closedir/"
description: "zzip_closedir – stop usage."
---

<p>zzip_closedir – stop usage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
int
zzip_closedir(ZZIP_DIR* dir)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_closedir</i> function is the equivalent of <i><a href="/docs/linux/man/3-closedir/">closedir</a>(3)</i> for a realdir or zipfile.</p>
<p> <br/> The <i>zzip_closedir</i> function is magic - if the given arg-ZZIP_DIR is a real directory, it will call the real <i><a href="/docs/linux/man/3-closedir/">closedir</a>(3)</i> and then free the wrapping ZZIP_DIR structure. Otherwise it will divert to <i>zzip_dir_close</i> which will free the ZZIP_DIR structure.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
