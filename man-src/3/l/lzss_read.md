---
title: "lzss_read(3)"
name: "lzss_read"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lzss_read/"
description: "lzss_read – Decompresses data using LZSS. Allegro game programming library."
---

<p>lzss_read – Decompresses data using LZSS. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int lzss_read(PACKFILE *file, LZSS_UNPACK_DATA *dat, int s, unsigned char *buf);</code></pre><h2>DESCRIPTION</h2>
<p>Unpacks from `dat' into `buf', until either EOF is reached or `s' bytes have been extracted from `file'.</p> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes added to the buffer `buf'.</p>

 <h2>SEE ALSO</h2>
<p><b>free_lzss_unpack_data</b>(3alleg4)</p>
