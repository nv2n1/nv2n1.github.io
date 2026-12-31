---
title: "packfile(3)"
name: "packfile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-packfile/"
description: "PACKFILE – Packfile structure, similar to the libc FILE structure. Allegro game programming library."
---

<p>PACKFILE – Packfile structure, similar to the libc FILE structure. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct PACKFILE</code></pre><h2>DESCRIPTION</h2>
<p>A packfile structure, similar to the libc FILE structure. Read chapter &quot;File and compression routines&quot; for a description on how to obtain/use this structure. Note that prior to version 4.1.18, some internal fields were accidentally documented - but PACKFILE should be treated as an opaque structure, just like the libc FILE type.</p>
 <h2>SEE ALSO</h2>
<p><b>pack_fopen</b>(3alleg4), <b>pack_fopen_chunk</b>(3alleg4), <b>pack_fopen_vtable</b>(3alleg4), <b>expackf</b>(3alleg4)</p>
