---
title: "fcfini(3)"
name: "fcfini"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfini/"
description: "FcFini – finalize fontconfig library"
---

<p>FcFini – finalize fontconfig library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcFini (void);</code></pre><h2>DESCRIPTION</h2>
<p>Frees all data structures allocated by previous calls to fontconfig functions. Fontconfig returns to an uninitialized state, requiring a new call to one of the FcInit functions before any other fontconfig function may be called.</p>
