---
title: "create_lzss_unpack_data(3)"
name: "create_lzss_unpack_data"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_lzss_unpack_data/"
description: "create_lzss_unpack_data – Creates an LZSS structure for decompression. Allegro game programming library."
---

<p>create_lzss_unpack_data – Creates an LZSS structure for decompression. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
LZSS_UNPACK_DATA *create_lzss_unpack_data(void);</code></pre><h2>DESCRIPTION</h2>
<p>Creates an LZSS_UNPACK_DATA structure, which can be used for LZSS decompression reading PACKFILEs.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the structure, or NULL if there was an error.</p>
 <h2>SEE ALSO</h2>
<p><b>free_lzss_unpack_data</b>(3alleg4)</p>
