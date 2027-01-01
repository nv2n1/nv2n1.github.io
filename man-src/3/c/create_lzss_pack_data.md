---
title: "create_lzss_pack_data(3)"
name: "create_lzss_pack_data"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_lzss_pack_data/"
description: "create_lzss_pack_data – Creates an LZSS structure for compression. Allegro game programming library."
---

<p>create_lzss_pack_data – Creates an LZSS structure for compression. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
LZSS_PACK_DATA *create_lzss_pack_data(void);</code></pre><h2>DESCRIPTION</h2>
<p>Creates an LZSS_PACK_DATA structure, which can be used for LZSS compression with PACKFILEs.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the structure, or NULL if there was an error.</p>
 <h2>SEE ALSO</h2>
<p><b>free_lzss_pack_data</b>(3alleg4)</p>
