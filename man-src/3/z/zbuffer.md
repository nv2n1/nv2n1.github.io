---
title: "ZBUFFER(3)"
name: "zbuffer"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zbuffer/"
description: "ZBUFFER – Stores 3d zbuffer information. Allegro game programming library."
---

<p>ZBUFFER – Stores 3d zbuffer information. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct BITMAP ZBUFFER</code></pre><h2>DESCRIPTION</h2>
<p>Structure used by Allegro's 3d zbuffered rendering functions. You are not supposed to mix ZBUFFER with BITMAP even though it is currently possible to do so. This is just an internal representation, and it may change in the future.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
