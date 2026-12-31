---
title: "pack_fwrite(3)"
name: "pack_fwrite"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_fwrite/"
description: "pack_fwrite – Writes n bytes to the stream. Allegro game programming library."
---

<p>pack_fwrite – Writes n bytes to the stream. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
long pack_fwrite(const void *p, long n, PACKFILE *f);</code></pre><h2>DESCRIPTION</h2>
<p>Writes `n' bytes to the stream `f' from memory location pointed to by `p'.</p> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes written, which will be less than n if an error occurs. Error codes are stored in errno.</p>
 <h2>SEE ALSO</h2>
<p><b>pack_fopen</b>(3alleg4), <b>pack_fopen_chunk</b>(3alleg4), <b>pack_feof</b>(3alleg4)</p>
