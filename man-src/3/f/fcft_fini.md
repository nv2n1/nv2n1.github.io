---
title: "fcft_fini(3)"
name: "fcft_fini"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_fini/"
description: "fcft_fini – release global resources"
---

<p>fcft_fini – release global resources</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;
void fcft_fini(void);</code></pre><h2>DESCRIPTION</h2>
<p>Free's all global resources: the font cache, thread synchronization primitives, and calls <b>FT_Done_FreeType</b>() and <b>FcFini</b>().</p>
<p>Calling <b>fcft_fini</b>() is usually not required, but is needed for clean Valgrind runs.</p> <h2>SEE ALSO</h2>
<p><b>fcft_init</b>(), <b>FT_Done_FreeType</b>(), <b>FcFini</b>()</p>
