---
title: "PS_open_mem(3)"
name: "ps_open_mem"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_open_mem/"
description: "PS_open_mem – Creates a PostScript document in memory"
---

<p>PS_open_mem – Creates a PostScript document in memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_open_mem(PSDoc *psdoc, size_t (*writeproc)(PSDoc *p, void *data, size_t size))</code></pre><h2>DESCRIPTION</h2>
<p>Creates a PostScript document in memory. It actually does it by using the given output function instead of using the internal file output function. It is up to the application calling this function, what to do with the data passed to the writeproc. The writeproc must return the number of written bytes. writeproc is usually called at least once within any other function.</p> <h2>RETURN VALUE</h2>
<p>Returns -1 in case of an error and 0 otherwise.</p> <h2>SEE ALSO</h2>
<p>PS_open_fp(3), PS_open_file(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
