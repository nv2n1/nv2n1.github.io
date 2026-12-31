---
title: "zzip_compr_str(3)"
name: "zzip_compr_str"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_compr_str/"
description: "zzip_compr_str – compr name."
---

<p>zzip_compr_str – compr name.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
zzip_char_t*
zzip_compr_str(int compr)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_compr_str</i> function returns the static const string of the known compression methods, Unknown id values will return just &quot;zipped&quot; as the string code.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
